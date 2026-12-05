# 构建说明（高层） — 不是复现教程

> [!WARNING]
> 本仓库是**发布/文档仓库**，不是从零可复现的构建工程。构建自定义 A7 IV 固件需要逆向、解包/重打包、ARM 模块
> 注入、校验和重签名；其中任何一步出错都可能让相机变砖。**不要拿这份文档当“一键构建”教程。**
>
> 本仓库**不包含** Sony 官方固件、完整固件镜像、分区备份、M4 工具或任何 Sony 私钥。请从 Sony 官方渠道获取
> 你自己的 6.02 包；不要向别人索要固件。

## 1. 技术来源

| 项目 | 作用 | 链接 |
| --- | --- | --- |
| Erlla custom firmware | A7 IV 自定义固件基底、M4 安装器、LUT/宽画幅/FL2/FL3 | https://github.com/Erlla/sony-a7m4-custom-firmware |
| ArcaneLantern open-gate test | Open Gate 内存补丁、design JSON、步骤库 | https://github.com/ArcaneLantern/a7iv-open-gate-test |
| DavidBuchanan314 ILCE-7M4-RE | 硬件、fastboot、payload 研究 | https://github.com/DavidBuchanan314/ILCE-7M4-RE |

## 2. 基础包

OG2 基于：

- **Erlla v0.1.3** 的 A7 IV 自定义固件（GPL-3.0 代码）
- **官方 Sony 6.02** 的固件内容（Sony 版权）
- **Open Gate** 的 4K 3:2 / 5.7K 3:2 设计

已知基础包：

| 包 | 大小 | SHA-256 |
| --- | ---: | --- |
| Erlla v0.1.3 `BODYDATA.DAT` | 757,480,856 | `cfb7929594f3f0a770b9fbecaff1269cd945bc0932e3ddbabf73050f8eda475f` |
| 本 OG2 发布包 | 757,480,856 | `5ae4dc9e09d2f6eaee6ac84f3990dde2f7bdcd137a07d32341957d389b521a86` |

**注意：** 这里的哈希只是识别用；不要用“哈希匹配”推断法律授权。

## 3. 构建流程（概念）

1. 从**你自己**的官方 6.02 包中提取分区（尤其 `nflasha15` 的 `appFw.so`、`nflasha8` 的
   `DmmCfg.bin`、`nflasha3` 的 `av-cam.bin`）。
2. 以 Erlla v0.1.3 为基底，保留其 LUT/宽画幅/FL2/FL3/菜单布局。
3. 按 Open Gate 的 design/步骤库，改：
   - 菜单页与三行数据（Off / 4K 3:2 / 5.7K 3:2）；
   - 传感器读出/输出尺寸、内存表、编码器表、MP4 writer；
   - 冷启动/重应用逻辑。
4. 把 ARM 模块放进 `appFw.so` 的空洞，补 program header/重定位。
5. 重打包分区 → tar/UFU → 重算校验 → 按目标签名流程生成可被更新器接受的包。
6. 用 M4 工具打 p1 更新器补丁，再在相机里更新。
7. **离线验证**：结构、CRC、哈希、反汇编、菜单遍历；**不要**用真机做第一次验证。

这不是“改一个字节”的工程。没有完整工具链和恢复能力，不建议自己构建。

## 4. 为什么不能直接发布“源码”？

- Sony 固件不是开源代码；不能把官方二进制当源码分发。
- Open Gate 的 public 研究包含设计/脚本，但**不包含** Sony 的完整镜像、密钥或可重新分发的固件。
- 本仓库只提供**文档、校验值和小工具**；完整镜像是否发布由你决定并承担版权风险。

## 5. 许可证

- **Erlla 上游代码**：GPL-3.0。若你分发其代码/衍生代码，遵守 GPL。
- **Sony 固件**：Sony 版权，**不**按 GPL 授权；不要声称“开源固件”。
- **本仓库文档**：GPL-3.0（与上游一致）；见 [../LICENSE](../LICENSE) 与 [../NOTICE.md](../NOTICE.md)。

## 6. 不要做的事

- 不要向别人索要/分发 Sony 官方固件。
- 不要发布别人的 eMMC 备份、p1 备份、序列号或校准数据。
- 不要用“解锁”“破解”“永久免费”等误导性描述。
- 不要在未验证的机身上刷。
- 不要把完整 757 MB 镜像提交进 Git；只能放 Release 附件，或干脆不挂。

## 7. 相关

- [INSTALL.md](INSTALL.md)
- [RECOVERY.md](RECOVERY.md)
- [POST_PROCESS.md](POST_PROCESS.md)
- [FAQ.md](FAQ.md)
