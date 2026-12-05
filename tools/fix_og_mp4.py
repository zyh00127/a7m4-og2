import struct, sys, os

def boxes(buf, start, end):
    i = start; out = []
    while i + 8 <= end:
        size = struct.unpack('>I', buf[i:i+4])[0]; typ = buf[i+4:i+8].decode('latin1'); hdr = 8
        if size == 1:
            size = struct.unpack('>Q', buf[i+8:i+16])[0]; hdr = 16
        elif size == 0:
            size = end - i
        out.append((typ,i,size,hdr)); i += size
        if size < 8: break
    return out

def child(buf, box, wanted):
    typ,i,size,hdr = box
    for b in boxes(buf, i+hdr, i+size):
        if b[0] == wanted: return b
    return None

class BR:
    def __init__(self, b): self.b=b; self.p=0
    def u(self, n):
        v=0
        for _ in range(n):
            v=(v<<1) | ((self.b[self.p>>3] >> (7-(self.p&7))) & 1); self.p+=1
        return v
    def ue(self):
        z=0
        while self.u(1)==0: z+=1
        return (1<<z)-1 + (self.u(z) if z else 0)

def unescape(b):
    out=bytearray(); i=0
    while i < len(b):
        if i+2 < len(b) and b[i]==0 and b[i+1]==0 and b[i+2]==3:
            out += b[i:i+2]; i += 3
        else:
            out.append(b[i]); i += 1
    return bytes(out)

def sps_dims(nal):
    rb = unescape(nal[2:]); br = BR(rb)
    br.u(4); msl = br.u(3); br.u(1)
    br.u(2); br.u(1); br.u(5); br.u(32); br.u(48); br.u(8)
    sp=[]; sl=[]
    for i in range(msl):
        sp.append(br.u(1)); sl.append(br.u(1))
    if msl>0:
        for i in range(msl,8): br.u(2)
    for i in range(msl):
        if sp[i]: br.u(88)
        if sl[i]: br.u(8)
    br.ue(); cf = br.ue()
    if cf == 3: br.u(1)
    w = br.ue(); h = br.ue()
    return w,h

def analyze(data):
    res = {}
    moov = None
    for b in boxes(data,0,len(data)):
        if b[0]=='moov': moov=b
    if moov is None: raise SystemExit('no moov')
    for t in boxes(data, moov[1]+moov[3], moov[1]+moov[2]):
        if t[0] != 'trak': continue
        mdia = child(data,t,'mdia'); hdlr = child(data,mdia,'hdlr')
        off = hdlr[1]+hdlr[3]
        if data[off+8:off+12] != b'vide': continue
        tkhd = child(data,t,'tkhd'); voff = tkhd[1]+tkhd[3]; ver = data[voff]
        p = voff+76 if ver==0 else voff+88
        cw = struct.unpack('>I', data[p:p+4])[0]>>16; ch = struct.unpack('>I', data[p+4:p+8])[0]>>16
        minf = child(data,mdia,'minf'); stbl = child(data,minf,'stbl')
        stsd = child(data,stbl,'stsd'); ent = stsd[1]+stsd[3]+8
        ew = struct.unpack('>H', data[ent+32:ent+34])[0]; eh = struct.unpack('>H', data[ent+34:ent+36])[0]
        esz = struct.unpack('>I', data[ent:ent+4])[0]; endent = ent+esz; j = ent+86
        sw = sh = 0
        while j + 8 <= endent:
            bsz = struct.unpack('>I', data[j:j+4])[0]; btyp = data[j+4:j+8].decode('latin1')
            if btyp == 'hvcC':
                cfg = data[j+8:j+bsz]; num = cfg[22]; q = 23
                for _ in range(num):
                    nt = cfg[q] & 0x3f; nn = struct.unpack('>H', cfg[q+1:q+3])[0]; q += 3
                    for k in range(nn):
                        ln = struct.unpack('>H', cfg[q:q+2])[0]; nal = cfg[q+2:q+2+ln]; q += 2+ln
                        if nt == 33: sw, sh = sps_dims(nal)
            if bsz < 8: break
            j += bsz
        res['tkhd_off']=p; res['stsd_off']=ent+32; res['container']=(cw,ch); res['stsd']=(ew,eh); res['sps']=(sw,sh)
    return res

def patch(src, dst, force=False):
    data = bytearray(open(src,'rb').read())
    a = analyze(data)
    W,H = a['sps']
    if W == 0: raise SystemExit('no SPS found in ' + src)
    need = (a['container']!=(W,H)) or (a['stsd']!=(W,H))
    print(os.path.basename(src), 'container', a['container'], 'stsd', a['stsd'], 'SPS', (W,H))
    if not need and not force:
        print('  already consistent, skipping:', dst)
        return False
    p = a['tkhd_off']
    struct.pack_into('>I', data, p, W<<16)
    struct.pack_into('>I', data, p+4, H<<16)
    e = a['stsd_off']
    struct.pack_into('>H', data, e, W)
    struct.pack_into('>H', data, e+2, H)
    open(dst,'wb').write(bytes(data))
    print('  patched ->', dst, os.path.getsize(dst))
    return True

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        print('usage: fix_og_mp4.py <input.mp4> <output.mp4>   |   fix_og_mp4.py <folder>')
        raise SystemExit(2)
    if len(args) == 1:
        d = args[0]
        if os.path.isdir(d):
            out = os.path.join(d, 'fixed'); os.makedirs(out, exist_ok=True)
            for n in sorted(os.listdir(d)):
                if n.lower().endswith('.mp4'):
                    patch(os.path.join(d,n), os.path.join(out, n))
        else:
            print('need output path when input is a file')
            raise SystemExit(2)
    else:
        patch(args[0], args[1])

