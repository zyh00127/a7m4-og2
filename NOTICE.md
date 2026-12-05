# NOTICE — 版权、许可证与第三方组件

本仓库是**非官方社区项目**，与 Sony 无关联。以下说明用于区分代码、文档和 Sony 固件的权利归属。

## 1. 本仓库代码/文档

- 许可证：**GNU GPL v3.0**（见 [LICENSE](LICENSE)）。
- 适用于：本仓库中的文档、脚本、辅助工具（包括 `tools/fix_og_mp4.py`）以及由本项目原创的代码。
- 不适用于：Sony 固件、Sony 商标、Sony 私有库、相机校准/身份数据、第三方工具。

## 2. Sony 固件

- `BODYDATA.DAT` 是完整修改固件，包含 Sony 固件代码。
- Sony 保留其固件、商标、专利和其他知识产权。
- 本项目**不授予**任何 Sony 固件、商标或专利许可。
- Sony 固件 EULA 禁止反向工程；分发完整修改镜像可能违反 EULA/版权，并可能被 GitHub DMCA 下架。
- **推荐发布方式：** 不挂完整 DAT，只发布构建说明、补丁和校验值，让用户从 Sony 官方渠道获取 6.02。

## 3. 上游与第三方

| 项目 | 用途 | 许可证/说明 |
| --- | --- | --- |
| [Erlla/sony-a7m4-custom-firmware](https://github.com/Erlla/sony-a7m4-custom-firmware) | 自定义固件基底、M4 工具、LUT/宽画幅/FL2/FL3 | GPL-3.0 |
| [ArcaneLantern/a7iv-open-gate-test](https://github.com/ArcaneLantern/a7iv-open-gate-test) | Open Gate 内存补丁研究 | 见上游仓库 |
| [DavidBuchanan314/ILCE-7M4-RE](https://github.com/DavidBuchanan314/ILCE-7M4-RE) | 硬件/fastboot 研究 | 见上游仓库 |
| M4 Camera Tool | Windows 安装器 | 由 Erlla 发布；本仓库不重新打包 |
| Sony firmware | 相机固件 | Sony 版权；不按 GPL 授权 |

## 4. 商标

“Sony”“ILCE-7M4”“A7 IV”等是 Sony 的商标。本仓库仅作**描述性使用**，不表示 Sony 认可、赞助或支持本项目。
不要使用 Sony logo、官方字体、官方包装或“Sony 官方”字样宣传本项目。

## 5. 隐私与设备数据

- 不要上传/发布 eMMC 备份、p1 备份、序列号、校准数据、日志中的个人信息。
- 本仓库的 Issue 模板要求用户不要上传这些内容；维护者也应删除误传内容。

## 6. 联系与下架

如果你是权利人或其代理，认为本仓库内容侵犯你的权利，请通过仓库 Issue/联系邮箱提出，并附上具体文件路径和
权利证明。维护者应在核实后及时处理。
