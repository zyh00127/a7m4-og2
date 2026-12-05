# v1.0.0-og2 — A7 IV 三档 Open Gate（OG2 稳定构建）

**ILCE-7M4（A7 IV）专用 · 非官方社区固件 · 基于 Erlla v0.1.3 · 三档 Open Gate**

> [!CAUTION]
> **这可能让你的相机变砖。**
>
> 本发布是**非官方、实验性**固件。刷入可能导致相机永久无法开机、启动循环、设置/素材丢失，或失去 Sony 保修。
> 目前只在**一台 ILCE-7M4（国行）**上连续实拍验证多日，不能保证其他机身、地区、卡或电脑。
>
> **与 Sony 无关联，未获 Sony 授权或背书。** Sony、ILCE-7M4、A7 IV 是 Sony 的商标。
>
> **没有救砖链路不要刷：** Multi 转接线 + RP2040-Zero 启动桥 + **你自己的**完整 eMMC 备份。安装工具做的 p1
> 备份**不是**全盘备份。没有这些，失败后可能无法恢复。
>
> **版权提醒：** 本附件是完整修改固件，包含 Sony 固件代码；Sony EULA 禁止反向工程。公开发布完整镜像可能收到
> 版权/EULA 投诉或 GitHub DMCA 下架。详见 [DISCLAIMER.md](https://github.com/zyh00127/a7m4-og2/blob/main/DISCLAIMER.md) 与 [NOTICE.md](https://github.com/zyh00127/a7m4-og2/blob/main/NOTICE.md)。

## 这个版本是什么

`OG2` 是“三档 Open Gate”稳定构建：

| 模式 | 分辨率 | 说明 |
| --- | --- | --- |
| **关** | — | 恢复原始传感器读出/输出行为 |
| **4K 3:2** | **3840 × 2560** | 全传感器宽度，无裁切；可机内回放 |
| **5.7K 3:2** | **5760 × 3840** | 全传感器宽度，无裁切；不可机内回放 |

菜单入口：`MENU > Shooting > Media > Open Gate`（中文：`MENU > 拍摄 > 媒体 > Open Gate`）。

设置写入相机内的 `/setting/open_gate.dat`；拔电池后，下一次把 Still/Movie/S&Q 拨到**拍照档**时会重新应用。

### 继承自 Erlla v0.1.3

- 自定义 LUT（16 槽，8 项微调 + 强度）
- 宽画幅拍照：17:6、65:24、5:4、7:6、21:9、2.35:1
- FL2 / FL3 Creative Look（含 ARW 元数据）
- 副厂电池百分比 / 去除提示
- FX2 风格 AWB 优先级
- 副厂镜头 AF 能力过滤

### 已移除

- **自定义快门声菜单**
- **自定义对焦声菜单**

它们的菜单页在本构建里被 **Open Gate** 使用。如果你从 v0.1.3 升级且开着自定义快门/对焦声，**先关掉再刷**；
刷完后没有菜单可以关。

## 下载

| 文件 | 大小（字节） | SHA-256 |
| --- | ---: | --- |
| `BODYDATA.DAT` | 757,480,856 | `5ae4dc9e09d2f6eaee6ac84f3990dde2f7bdcd137a07d32341957d389b521a86` |
| `SHA256SUMS.txt` | 257 | 见文件 |
| `M4_1.03_Windows_x64.zip`（上游安装器，**不在此附件**） | 84,657,615 | `9991f463758ccf56eef7422ae207eb9bd8804ec7f6435bd3861ddf4e68305074` |

安装器从 Erlla 的
[v0.1.3 release](https://github.com/Erlla/sony-a7m4-custom-firmware/releases/tag/A7M4-ToolKit-v0.1.3) 下载。
**不要把 M4 工具重新打包进本仓库**；保持原始 ZIP 和哈希。

校验：

```powershell
certutil -hashfile BODYDATA.DAT SHA256
```

期望输出：

```
5ae4dc9e09d2f6eaee6ac84f3990dde2f7bdcd137a07d32341957d389b521a86
```

或：

```bash
shasum -a 256 BODYDATA.DAT
```

> 哈希对不上就不要刷。**任何“网盘加速/重新打包/去签名”版本都不要用。**

## 兼容性 / 测试记录

| 项目 | 结果 |
| --- | --- |
| 机身 | ILCE-7M4（A7 IV） |
| 刷入前 | 官方 Sony **6.02** |
| 刷入后 | 自定义 **6.01** |
| 地区 | 国行（中国大陆） |
| 卡 | CFexpress Type A / Sony V60 SD |
| 录制 | 4K 3840×2560、5.7K 5760×3840，10-bit 4:2:2，23.98p |
| 稳定性 | 连续多日实拍；未出现启动循环或录制中断 |
| 未验证 | 其他地区机身、A7C II、A7S III、FX 系列、Mac 安装器、其他卡 |

**只支持 ILCE-7M4。** 不要刷到 A7C II / A7M4 之外机身；硬件和分区布局不同。

## 安装（必须按顺序）

### 0. 先确认你有救砖能力

- [ ] Multi 15-pin 转接 + RP2040-Zero 启动桥（能进 fastboot）
- [ ] **你自己相机**的完整 eMMC 备份（17 个分区；不是 M4 工具的 p1 备份）
- [ ] 原厂 Sony 电池，电量充足
- [ ] Windows 电脑 + M4 相机工具 1.03
- [ ] 相机当前是**官方 6.02**，能正常开机

**缺任何一项，不要开始。** 详细恢复流程：[docs/RECOVERY.md](https://github.com/zyh00127/a7m4-og2/blob/main/docs/RECOVERY.md)。

### 1. 准备卡和包

1. 备份卡里的照片/视频。
2. 把 `BODYDATA.DAT` 放到**卡槽 1 的存储卡根目录**（不是文件夹，不要改名）。
3. 卡插回相机卡槽 1。

### 2. 让 M4 工具打更新器补丁

1. 相机开机；`MENU > Setup > USB > USB Connection Mode` 选 **Mass Storage**。
2. 用 USB 连接电脑；以管理员身份运行 `M4相机工具.exe`。
3. 勾选“相机已开机、USB 已连接、电量充足”，点 **写入补丁**。
4. 等待备份 + 补丁 + 完整回读。**提示重新插拔 USB 时保持相机开机**；此时**不要**去相机里更新。
5. 只有看到 **可以拔下 USB 开始更新**，才继续。

> 如果 M4 工具提示**当前相机固件非 6.02**，立即停止。说明相机不是官方 6.02 基底，补丁未写入；不要反复点。
> 先恢复到官方 6.02，再重来。

### 3. 在相机里更新

1. 保持相机开机，**拔掉 USB**。
2. 回到拍摄界面，打开 **版本 / 软件更新**。
3. 目标版本应显示 **6.01**（自定义标签）。确认后执行。
4. 屏幕可能黑几分钟；**不要关机、不要拔卡、不要拔电池、不要动拨盘**。等相机自己重启。
5. 如果超过 **20–30 分钟**完全无反应，按 [docs/RECOVERY.md](https://github.com/zyh00127/a7m4-og2/blob/main/docs/RECOVERY.md) 处理，不要反复按电源。

### 4. 首次验收

- 版本显示 **6.01**。
- `MENU > Shooting > Media > Open Gate` 能看到 **关 / 4K 3:2 / 5.7K 3:2**。
- 拍照档选 **4K 3:2** → 拨到电影档 → 录一段 → 文件应为 3840×2560。
- 选 **5.7K 3:2** → 录一段 → 文件应为 5760×3840；机内不能回放是正常的。
- 拍一张普通照片，确认保存/回放正常。
- 重新连接 USB，点 **更新已结束**，再点 **恢复普通 USB**。

### 5. 录制设置

| 相机 | 格式 | 帧率 | 其它 |
| --- | --- | --- | --- |
| NTSC | XAVC HS 4K / XAVC S 4K | 24p | 全画幅，代理关 |
| PAL | XAVC S 4K | 25p | 全画幅，代理关 |

**5.7K 实际约 300 Mbps**，菜单可能仍写 100M；用 CFexpress Type A 或 V60/V90 SD。

## 已知问题

- **5.7K 不能机内回放**；4K 3:2 可以。
- **部分 NLE 显示 3840×2160**：MP4 容器仍写旧尺寸，SPS 是 3840×2560。用
  [tools/fix_og_mp4.py](https://github.com/zyh00127/a7m4-og2/blob/main/tools/fix_og_mp4.py) 只改容器宽高；不转码、不丢 rtmd 轨。详见
  [docs/POST_PROCESS.md](https://github.com/zyh00127/a7m4-og2/blob/main/docs/POST_PROCESS.md)。
- **模式只能在拍照档切换**；电影档显示“当前禁用”。
- **拔电池后**如果相机从电影档启动，先拨到拍照档一次。
- **没有 1080p Open Gate、没有全画幅 4K60、没有变形宽银幕预览。**
- **自定义快门/对焦声菜单已移除。**
- **只在一台相机验证**；其他地区/机身不保证。

## 救砖（摘要）

失败表现：黑屏循环、无法开机、或电脑枚举为 `USB\VID_18D1&PID_4EE0`（fastboot）。

1. **不要**继续插卡重刷，不要反复拔电池。
2. 用 RP2040 桥 + Multi 线进入 fastboot。
3. **只写回你自己的 17 分区备份**；不要用别人的备份。
4. 没有 fastboot、没有备份，就联系维修；不要盲写。

完整步骤、接线和风险：[docs/RECOVERY.md](https://github.com/zyh00127/a7m4-og2/blob/main/docs/RECOVERY.md)。

## 发布者需要知道的事（GitHub 规则）

- **不要把 757 MB 的 DAT 提交进 Git**：GitHub 普通文件上限 100 MB，会被拒绝。放 **Release 附件**（上限 2 GiB）。
- **不要用 Git LFS** 代替 Release 附件；LFS 会让 clone 变得很重，而且不是发布固件的正确位置。
- **Release 必须带**：tag、标题、说明、`BODYDATA.DAT`、`SHA256SUMS.txt`；**标记为 Latest**。
- **README 必须放**：警告、兼容性、安装、救砖、哈希、许可证/版权、致谢。
- **Issue 模板必须要求**：机身、刷前/刷后版本、哈希、安装方式、卡、录制设置、NLE、日志/短视频；**禁止上传
  eMMC 备份、p1 备份、序列号、个人信息**。
- **版权风险**：完整 DAT 含 Sony 代码。GitHub 可能因 DMCA 下架；最安全的做法是只发布源码/构建说明和哈希。
- **不要用 Sony logo / “Sony 官方” / “解锁” / “破解” 作为卖点**；明确“非官方、无关联、无担保”。

## 校验值

```
5ae4dc9e09d2f6eaee6ac84f3990dde2f7bdcd137a07d32341957d389b521a86  BODYDATA.DAT
9991f463758ccf56eef7422ae207eb9bd8804ec7f6435bd3861ddf4e68305074  M4_1.03_Windows_x64.zip
```

## 致谢

- **Erlla** — A7 IV 自定义固件、M4 相机工具、自定义 LUT/宽画幅/FL2/FL3。
- **ArcaneLantern** — Open Gate 内存补丁研究。
- **DavidBuchanan314** — ILCE-7M4 逆向与 fastboot payload。
- **测试和反馈的用户。**

## 许可证

仓库代码/文档：**GPL-3.0**（见 [LICENSE](https://github.com/zyh00127/a7m4-og2/blob/main/LICENSE)）。Sony 固件仍是 Sony 版权，**不**按 GPL-3.0 授权；
本发布不授予任何 Sony 商标或固件许可。见 [NOTICE.md](https://github.com/zyh00127/a7m4-og2/blob/main/NOTICE.md) 与 [DISCLAIMER.md](https://github.com/zyh00127/a7m4-og2/blob/main/DISCLAIMER.md)。

---

## English summary

**Unofficial 3-position Open Gate for the Sony ILCE-7M4 (A7 IV).** Based on Erlla's v0.1.3 custom firmware.

- Modes: **Off / 4K 3:2 (3840×2560) / 5.7K 3:2 (5760×3840)**, full sensor.
- Menu: `MENU > Shooting > Media > Open Gate`. Change it in stills mode; it stays on in movie mode.
- Requires **official Sony 6.02** before installing. The custom build reports **6.01**.
- **5.7K is ~300 Mbps**, cannot be played back in camera; some NLEs need the container dimensions fixed.
- **Brick risk is real.** Do not install without a Multi/RP2040 recovery path and **your own** full eMMC backup.
- **Not affiliated with Sony.** The full firmware image contains Sony code; Sony's EULA prohibits reverse
  engineering. Publishing it may trigger a DMCA takedown. The safest release is source/build instructions plus
  checksums, without the full image.
- Code/docs: GPL-3.0. Sony firmware is not licensed by this project.
