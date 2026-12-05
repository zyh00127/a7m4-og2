# A7 IV Open Gate — OG2（三档）

[English](README.md)

`OG2` 是给 **Sony ILCE-7M4（A7 IV）** 的非官方社区固件，基于
[Erlla 自定义固件 v0.1.3](https://github.com/Erlla/sony-a7m4-custom-firmware)，新增三档 **Open Gate**：

- **关**
- **4K 3:2** — 3840 × 2560，全传感器宽度，无裁切
- **5.7K 3:2** — 5760 × 3840，全传感器宽度，无裁切

入口在 `MENU > 拍摄 > 媒体 > Open Gate`。设置会保存在相机里；拔电池后，下一次把 Still/Movie/S&Q
拨到**拍照档**时会重新应用。

> [!WARNING]
> **非官方实验性固件。刷入可能导致相机永久变砖、启动循环、设置丢失，或被 Sony 拒保。**
>
> - 目前只在**一台 ILCE-7M4（国行）**上连续实拍验证多日。
> - **与 Sony 无关联，未获 Sony 授权或背书。** Sony、ILCE-7M4、A7 IV 是 Sony 的商标。
> - 下载的 `BODYDATA.DAT` 是**完整修改固件**，包含 Sony 固件代码。Sony EULA 禁止反向工程；分发完整镜像
>   可能收到版权/EULA 投诉，甚至 GitHub DMCA 下架。下载前请读 [DISCLAIMER.md](DISCLAIMER.md)。
> - **没有救砖链路不要刷**：Multi 转接线、RP2040-Zero 启动桥，以及**你自己的**完整 eMMC 备份。安装工具做的 p1
>   备份**不是**全盘备份。
> - 不接受全部风险，就不要下载或安装。

**更安全的发布方式：** 仓库只放源码/构建说明、校验值和文档，**不要挂完整 Sony 衍生 DAT**；让用户用自己下载的
官方 6.02 构建。详见下文“发布与版权”。

## 功能

| 功能 | 说明 | 位置 |
| --- | --- | --- |
| **Open Gate** | 关 / 4K 3:2（3840×2560）/ 5.7K 3:2（5760×3840），全传感器 | `MENU > 拍摄 > 媒体 > Open Gate` |
| **自定义 LUT** | 16 个可导入 LUT，8 项微调 + 强度 | Erlla v0.1.3 菜单（见上游 README） |
| **宽画幅拍照** | 17:6、65:24、5:4、7:6、21:9、2.35:1 | `纵横比` |
| **FL2 / FL3** | FX2 的 Creative Look，ARW 元数据可切换 | `Creative Look` |
| **副厂电池** | 显示百分比，去掉提示 | 自动 |
| **AWB 调校** | FX2 风格的白平衡优先级 | 自动 |
| **镜头 AF 过滤** | 保留副厂镜头报告的能力 | 自动 |

**从 v0.1.3 移除：** 自定义快门声、对焦声菜单。它们的菜单页在本构建里被 Open Gate 使用。如果你从 v0.1.3
升级且开着自定义快门/对焦声，**先关掉再刷**；本构建没有菜单可以关。

## 下载

| 文件 | 大小（字节） | SHA-256 |
| --- | ---: | --- |
| [`BODYDATA.DAT`](https://github.com/zyh00127/a7m4-og2/releases/download/v1.0.0-og2/BODYDATA.DAT) | 757,480,856 | `5ae4dc9e09d2f6eaee6ac84f3990dde2f7bdcd137a07d32341957d389b521a86` |
| `M4_1.03_Windows_x64.zip`（上游安装器，不随包提供） | 84,657,615 | `9991f463758ccf56eef7422ae207eb9bd8804ec7f6435bd3861ddf4e68305074` |

发布页：`https://github.com/zyh00127/a7m4-og2/releases/tag/v1.0.0-og2`（把 `zyh00127/a7m4-og2` 换成你的仓库）。

**安装前相机必须是官方 Sony 6.02。** 刷完后版本显示 **6.01**，这是自定义固件标签，不是 Sony 官方版本。

刷前校验：

```powershell
certutil -hashfile BODYDATA.DAT SHA256
```

或：

```bash
shasum -a 256 BODYDATA.DAT
```

M4 相机工具是 Erlla 的安装器，从
[v0.1.3 release](https://github.com/Erlla/sony-a7m4-custom-firmware/releases/tag/A7M4-ToolKit-v0.1.3) 下载；本仓库
不附带。

## 安装（简版）

> **以下条件缺一不可：** 官方 6.02、原厂 Sony 电池、卡槽 1、Windows 电脑、M4 相机工具 1.03，以及已经验证过的
> 救砖链路 + **你自己的** eMMC 全盘备份。

1. 备份存储卡和相机设置。把 `BODYDATA.DAT` 放到**卡槽 1 的存储卡根目录**（不要放文件夹里）。
2. 相机 `MENU > 设置 > USB > USB 连接模式` 选 **海量存储器**，连接 USB；以管理员身份运行
   `M4相机工具.exe`，勾选确认，点 **写入补丁**。
3. 等工具明确显示 **可以拔下 USB 开始更新**。提示重新连接 USB 时**不要**更新。
4. 保持相机开机拔掉 USB，回到拍摄界面，进入 **版本/软件更新**，确认目标是 **6.01** 后执行。屏幕可能黑几分钟；
   不要碰相机、卡或电池，等它自己重启。
5. 重启后检查版本，打开 `MENU > 拍摄 > 媒体 > Open Gate`，依次测试关、4K 3:2、5.7K 3:2。重新连接
   USB，点 **更新已结束**，再点 **恢复普通 USB**。

完整步骤：[docs/INSTALL.md](docs/INSTALL.md)。救砖：[docs/RECOVERY.md](docs/RECOVERY.md)。

## 录制设置

| 相机 | 文件格式 | 帧率 | 其它 |
| --- | --- | --- | --- |
| NTSC | XAVC HS 4K 或 XAVC S 4K | 24p | 全画幅，代理录制关 |
| PAL | XAVC S 4K | 25p | 全画幅，代理录制关 |

开启 Open Gate 时，其它格式/帧率不工作。**5.7K 实际约 300 Mbps**，菜单可能仍显示 100M；用 CFexpress Type A
或高速 V60/V90 SD 卡。

## 已知问题

- **5.7K 不能机内回放**；4K 3:2 可以。
- **部分剪辑软件显示 3840×2160**：MP4 容器仍写旧尺寸，SPS 是 3840×2560。用
  [tools/fix_og_mp4.py](tools/fix_og_mp4.py) 只改容器宽高，或手动设项目尺寸。见
  [docs/POST_PROCESS.md](docs/POST_PROCESS.md)。
- **只能在拍照档切换模式**；电影档会显示“当前禁用”。
- **拔电池后**如果相机从电影档启动，先拨到拍照档一次。
- **没有 1080p Open Gate、没有全画幅 4K60、没有变形宽银幕预览。**
- **自定义快门/对焦声菜单已移除。**
- **只在一台相机、一个地区验证过**；其他地区/机身不保证。

## 救砖

更新失败可能让相机停在 `USB\VID_18D1&PID_4EE0`（fastboot）、黑屏循环或无法开机。不要反复重试 SD
更新。用 Multi/RP2040 救砖链路和**你自己的**全盘备份：

- [docs/RECOVERY.md](docs/RECOVERY.md)
- [Erlla Fastboot 文档](https://github.com/Erlla/sony-a7m4-custom-firmware/tree/main/fastboot)
- [DavidBuchanan314/ILCE-7M4-RE](https://github.com/DavidBuchanan314/ILCE-7M4-RE)

**绝对不要发布或使用别人的 eMMC 备份。** 备份可能含唯一校准和身份数据，写到别的机身很危险。

## 构建与来源

本仓库是**发布/文档仓库**，不是从零重写。Open Gate 方案来自：

- [Erlla/sony-a7m4-custom-firmware](https://github.com/Erlla/sony-a7m4-custom-firmware) — GPL-3.0 基底
- [ArcaneLantern/a7iv-open-gate-test](https://github.com/ArcaneLantern/a7iv-open-gate-test) — Open Gate 研究
- [DavidBuchanan314/ILCE-7M4-RE](https://github.com/DavidBuchanan314/ILCE-7M4-RE) — 硬件/fastboot 研究

见 [docs/BUILD.md](docs/BUILD.md)。可复现构建需要官方 6.02 包、解包/重打包工具和 ARM 模块构建；本仓库不包含
Sony 固件。

## 发布与版权

**上传 757 MB 镜像前先读这段。**

- **GitHub 文件限制：** 普通 Git blob 超过 100 MB 会被拒绝。`BODYDATA.DAT` 必须放在 **Release 附件**，
  不能提交进 Git 树。Release 附件上限 2 GiB，757 MB 可以，但上传慢。
- **不要用 Git LFS。** Release 附件不需要 LFS，LFS 反而让仓库更难 clone。
- **Sony EULA：** Sony 固件 EULA 禁止反向工程。完整修改的 `BODYDATA.DAT` 含 Sony 代码，发布可能触发
  DMCA 或账号/仓库处置。
- **最安全的发布形态：** 只放 README、安装/救砖文档、校验值和小工具；让用户自己从 Sony 获取官方 6.02 后
  构建/补丁。不要挂完整镜像。
- **如果仍然要挂：** 不要称其为“开源”，不要使用 Sony logo，明确写“非官方补丁”，并做好被 Sony 或 GitHub
  要求下架的准备。
- **许可证：** 仓库代码按上游 GPL-3.0；Sony 固件仍是 Sony 版权，**不**按 GPL-3.0 授权。见
  [NOTICE.md](NOTICE.md)。

## 致谢

- **Erlla** — A7 IV 自定义固件、M4 相机工具、自定义 LUT/宽画幅/FL2/FL3。
- **ArcaneLantern** — Open Gate 内存补丁研究。
- **DavidBuchanan314** — ILCE-7M4 逆向与 fastboot payload。
- **所有测试和反馈的人。**

## 许可证

本仓库代码/文档：**GPL-3.0**（见 [LICENSE](LICENSE)）。固件镜像和 Sony 组件**不**由本项目授权。见
[NOTICE.md](NOTICE.md) 与 [DISCLAIMER.md](DISCLAIMER.md)。
