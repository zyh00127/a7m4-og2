# A7 IV Open Gate — OG2 (3-position)

[中文说明](README.zh-CN.md)

`A7 IV Open Gate — OG2` is an unofficial community firmware for the **Sony ILCE-7M4 (A7 IV)**. It is based on
[Erlla's custom firmware v0.1.3](https://github.com/Erlla/sony-a7m4-custom-firmware) and adds a three-position
**Open Gate** menu:

- **Off**
- **4K 3:2** — 3840 × 2560, full sensor width, no crop
- **5.7K 3:2** — 5760 × 3840, full sensor width, no crop

The setting lives in `MENU > Shooting > Media > Open Gate`. It is saved in the camera and reapplied after a
battery pull the next time the Still/Movie/S&Q switch is on **stills**.

> [!WARNING]
> **Unofficial, experimental firmware. Installing it can permanently brick the camera, cause boot loops, erase
> settings, or make Sony refuse warranty service.**
>
> - Tested on **one ILCE-7M4** (mainland-China unit) over several days of real recording.
> - **Not affiliated with, authorized by, or endorsed by Sony.** Sony, ILCE-7M4 and A7 IV are trademarks of Sony.
> - The downloadable `BODYDATA.DAT` is a **full patched firmware image** and contains Sony firmware code. Sony's
>   EULA prohibits reverse engineering. Distributing the full image may lead to a copyright/EULA complaint and a
>   GitHub DMCA takedown. **Read [DISCLAIMER.md](DISCLAIMER.md) before downloading.**
> - **Do not install without a recovery path**: a Multi-port cable, an RP2040-Zero boot bridge, and **your own**
>   full eMMC backup. A p1 backup made by the install tool is **not** a full backup.
> - If you do not accept every risk, do not download or install this.

**A safer way to publish this project:** keep the source/build notes and checksums in the repository, and do **not**
attach the full Sony-derived `BODYDATA.DAT`. Ask users to build from their own official 6.02 package instead.
See “Publishing and copyright” below.

## Features

| Feature | What it does | Where |
| --- | --- | --- |
| **Open Gate** | Off / 4K 3:2 (3840×2560) / 5.7K 3:2 (5760×3840), full sensor | `MENU > Shooting > Media > Open Gate` |
| **Custom LUTs** | 16 importable looks, eight adjustments plus strength | Erlla v0.1.3 menu (see upstream README) |
| **Custom aspect ratios** | 17:6, 65:24, 5:4, 7:6, 21:9, 2.35:1 for stills | `Aspect Ratio` |
| **FL2 / FL3** | FX2 Creative Looks, including RAW metadata | `Creative Look` |
| **Third-party battery** | Shows percentage and removes the warning | Automatic |
| **AWB tuning** | FX2-style AWB priority values | Automatic |
| **Lens AF filter** | Keeps the capabilities reported by third-party lenses | Automatic |

**Removed from v0.1.3:** the custom shutter and focus-sound menus. Their menu page is used by Open Gate in this
build. If you are coming from v0.1.3 with a custom shutter/focus sound enabled, **turn it off before installing**;
this build has no menu to turn it off afterwards.

## Download

| File | Size (bytes) | SHA-256 |
| --- | ---: | --- |
| [BODYDATA.DAT](https://github.com/zyh00127/a7m4-og2/releases/download/v1.0.0-og2/BODYDATA.DAT) | 757,480,856 | `5ae4dc9e09d2f6eaee6ac84f3990dde2f7bdcd137a07d32341957d389b521a86` |
| `M4_1.03_Windows_x64.zip` (upstream installer, not included) | 84,657,615 | `9991f463758ccf56eef7422ae207eb9bd8804ec7f6435bd3861ddf4e68305074` |

The release page is `https://github.com/zyh00127/a7m4-og2/releases/tag/v1.0.0-og2`.

The camera must be on **official Sony 6.02** before the installer is used. The patched package reports **6.01**;
that is the custom firmware label, not an official Sony release.

Verify before flashing:

```powershell
certutil -hashfile BODYDATA.DAT SHA256
```

or:

```bash
shasum -a 256 BODYDATA.DAT
```

The M4 Camera Tool is Erlla's installer. Download it from the upstream
[v0.1.3 release](https://github.com/Erlla/sony-a7m4-custom-firmware/releases/tag/A7M4-ToolKit-v0.1.3). It is not
bundled here.

## Install (short version)

> **Do not start unless all of these are true:** official 6.02, original Sony battery, card slot 1, Windows PC,
> M4 Camera Tool 1.03, and a tested recovery chain with **your own** eMMC backup.

1. Back up your cards and camera settings. Put `BODYDATA.DAT` in the **root of the card in slot 1**.
2. Set `MENU > Setup > USB > USB Connection Mode` to **Mass Storage**, connect USB, run `M4相机工具.exe`
   as administrator, tick the confirmation, and click **写入补丁**.
3. Wait until the tool says **可以拔下 USB 开始更新**. Do **not** update while it asks you to reconnect USB.
4. Unplug USB with the camera still on. Go back to the shooting screen, open **Version / Software Update**, confirm
   the target is **6.01**, and execute. The screen can stay black for several minutes; do not touch the camera, card,
   or battery until it reboots.
5. After reboot, check the version, then open `MENU > Shooting > Media > Open Gate`. Test Off, 4K 3:2 and
   5.7K 3:2. Reconnect USB, click **更新已结束**, then **恢复普通 USB**.

Full step-by-step guide: [docs/INSTALL.md](docs/INSTALL.md). Recovery: [docs/RECOVERY.md](docs/RECOVERY.md).

## Recording settings

| Camera | File format | Frame rate | Also |
| --- | --- | --- | --- |
| NTSC | XAVC HS 4K or XAVC S 4K | 24p | Full frame, Proxy off |
| PAL | XAVC S 4K | 25p | Full frame, Proxy off |

Other formats and frame rates do not work while an Open Gate mode is active. **5.7K uses about 300 Mbps** even
though the menu may show 100M; use CFexpress Type A or a fast V60/V90 SD card.

## Known issues

- **5.7K cannot be played back in camera.** 4K 3:2 can.
- **Some editors show 3840×2160** because the MP4 container still advertises the stock size while the SPS says
  3840×2560. Use [tools/fix_og_mp4.py](tools/fix_og_mp4.py) to rewrite only the container dimensions, or set the
  clip/project size manually. See [docs/POST_PROCESS.md](docs/POST_PROCESS.md).
- **Mode can only be changed with the switch on stills.** In movie mode the item says it is disabled.
- **After a battery pull**, switch to stills once if the camera starts in movie mode.
- **No 1080p Open Gate, no 4K60 full-frame, no de-squeeze preview.**
- **Custom shutter and focus-sound menus are gone.**
- **Tested on one camera and one region.** Other regions/bodies are not guaranteed.

## Recovery

A failed update can leave the camera at `USB\VID_18D1&PID_4EE0` (fastboot), in a black-screen loop, or
unbootable. Do not keep retrying the SD update. Use the Multi/RP2040 recovery path and **your own** full backup:

- [docs/RECOVERY.md](docs/RECOVERY.md)
- [Erlla Fastboot documentation](https://github.com/Erlla/sony-a7m4-custom-firmware/tree/main/fastboot)
- [DavidBuchanan314/ILCE-7M4-RE](https://github.com/DavidBuchanan314/ILCE-7M4-RE)

**Never publish or use another camera's eMMC backup.** It can contain unique calibration and identity data, and
writing it to a different body is dangerous.

## Build and source

This repository is a **release/documentation repository**, not a clean-room reimplementation. The Open Gate approach
comes from:

- [Erlla/sony-a7m4-custom-firmware](https://github.com/Erlla/sony-a7m4-custom-firmware) — GPL-3.0 base
- [ArcaneLantern/a7iv-open-gate-test](https://github.com/ArcaneLantern/a7iv-open-gate-test) — Open Gate research
- [DavidBuchanan314/ILCE-7M4-RE](https://github.com/DavidBuchanan314/ILCE-7M4-RE) — hardware/fastboot research

See [docs/BUILD.md](docs/BUILD.md). A reproducible build requires the official 6.02 package, extraction and repacking
tools, and the ARM module build; no Sony firmware is included in this repository.

## Publishing and copyright

**Read this before you upload the 757 MB image.**

- **GitHub file limit:** a normal Git blob over 100 MB is rejected. Put `BODYDATA.DAT` in a **Release asset**,
  not in the Git tree. A Release asset can be up to 2 GiB; 757 MB is allowed but slow to upload.
- **Do not use Git LFS for this.** LFS is not needed for a release attachment and makes the repository harder to
  clone.
- **Sony EULA:** Sony's firmware EULA prohibits reverse engineering. A full patched `BODYDATA.DAT` contains
  Sony code. Publishing it can trigger a DMCA notice or account/repository action.
- **Safest release shape:** publish the README, install/recovery docs, checksums, and the small helper scripts. Ask
  users to obtain official 6.02 from Sony and build/patch it themselves. Do not attach the full image.
- **If you still attach the image:** do not call it “open source”, do not use Sony logos, state clearly that it is an
  unofficial patch, and be prepared to remove it if Sony or GitHub asks.
- **License:** repository code is GPL-3.0 (from the upstream project). Sony firmware remains Sony's copyrighted
  material and is **not** licensed under GPL-3.0. See [NOTICE.md](NOTICE.md).

## Credits

- **Erlla** — A7 IV custom firmware, M4 Camera Tool, custom LUT/aspect/FL2/FL3 work.
- **ArcaneLantern** — Open Gate memory-patch research.
- **DavidBuchanan314** — ILCE-7M4 reverse engineering and fastboot payloads.
- **Everyone who tested and reported results.**

## License

Code and documentation in this repository: **GPL-3.0** (see [LICENSE](LICENSE)). The firmware image and Sony
components are **not** licensed by this project. See [NOTICE.md](NOTICE.md) and [DISCLAIMER.md](DISCLAIMER.md).
