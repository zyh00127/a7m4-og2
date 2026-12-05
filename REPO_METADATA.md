# GitHub 仓库发布元数据（复制到仓库设置）

## 仓库名

优先：`a7m4-open-gate-og2`

备选：`a7iv-open-gate`、`ilce-7m4-open-gate`

> 不建议在仓库名里直接使用 “Sony” 作为品牌；描述里可以写 “for Sony A7 IV”，并注明无关联。

## About / 简介

**中文（350 字符内）：**

> 非官方 A7 IV（ILCE-7M4）三档 Open Gate 固件：关 / 4K 3:2（3840×2560）/ 5.7K 3:2（5760×3840），基于
> Erlla v0.1.3。含安装、救砖、校验与后期说明。与 Sony 无关联；刷机有变砖风险，先备份并准备救砖链路。

**English（350 chars）：**

> Unofficial 3-position Open Gate for Sony ILCE-7M4 (A7 IV): Off / 4K 3:2 / 5.7K 3:2, based on Erlla v0.1.3.
> Install, recovery, checksums and post-processing docs. Not affiliated with Sony. Brick risk — back up first.

## Topics

`sony-a7iv`, `ilce-7m4`, `open-gate`, `custom-firmware`, `firmware`, `video`,
`anamorphic`, `camera-hacks`, `a7m4`, `full-frame`

（GitHub topics 只用小写字母、数字、连字符；最多 20 个。）

## 首次 Release

| 字段 | 值 |
| --- | --- |
| Tag | `v1.0.0-og2` |
| Title | `v1.0.0-og2 — A7 IV 三档 Open Gate（OG2 稳定构建）` |
| Target | `main` |
| Latest | ✅ 勾选 |
| Pre-release | ❌ 不勾选 |
| Assets | `BODYDATA.DAT`（757,480,856 B）、`SHA256SUMS.txt` |

**Release body：** 直接使用 `GITHUB_RELEASE.md`。

**不要**把 `BODYDATA.DAT` 提交进 Git 树；只能作为 Release 附件。普通 Git 文件上限 100 MB，附件上限 2 GiB。

## 建议的仓库设置

- **Issues**：开启；使用 `.github/ISSUE_TEMPLATE/` 的表单。
- **Discussions**：开启（安装/兼容性问答），或关闭并把问题引导到 Issues。
- **Wiki**：关闭（避免过期文档）。
- **Projects**：可选。
- **Actions**：不需要为发布固件开 CI；如开，只跑 Markdown/链接检查，不跑刷机。
- **Branch protection**：`main` 要求 PR；至少 1 个 review。
- **Security**：开启 private vulnerability reporting；不要上传相机备份。
- **License**：GitHub 识别为 GPL-3.0（仓库已有 `LICENSE`）。
- **About**：填上面的简介 + topics；**不要**上传 Sony logo 作为 social preview。

## 置顶 Issue / Discussion

标题：

`READ FIRST — 安装前必读 / 救砖 / 兼容性`

正文：

- 只支持 ILCE-7M4；刷前必须官方 6.02。
- 需要 M4 1.03 + 原厂电池 + 卡槽 1 + 自己的全盘备份。
- 没有 Multi + RP2040 救砖链路不要刷。
- 5.7K 不能机内回放；NLE 尺寸问题看 POST_PROCESS。
- 不要上传 eMMC/p1 备份、序列号、个人信息。
- 完整包含 Sony 代码；发布有 DMCA 风险。

## Social preview 文案

**中文：**

> A7 IV 三档 Open Gate：关 / 4K 3:2 / 5.7K 3:2。非官方固件；先备份，再刷机。

**English：**

> 3-position Open Gate for A7 IV: Off / 4K 3:2 / 5.7K 3:2. Unofficial firmware. Back up before installing.

## 发布命令（可选）

如果已安装 GitHub CLI 并登录：

```bash
gh release create v1.0.0-og2 \
  --title "v1.0.0-og2 — A7 IV 三档 Open Gate（OG2 稳定构建）" \
  --notes-file GITHUB_RELEASE.md \
  --latest \
  BODYDATA.DAT SHA256SUMS.txt
```

上传后务必从另一台电脑/未登录浏览器下载一次，校验 SHA-256。

## 不要提交的文件

- `BODYDATA.DAT`（757 MB）
- 任何 eMMC/p1 备份、`manifest.json`
- 相机日志、序列号、校准数据
- M4 工具的 `state/` 目录
- 带个人路径的截图/日志
