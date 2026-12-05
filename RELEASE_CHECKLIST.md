# 发布检查清单 — A7 IV OG2

## A. 发布前（必须全过）

- [ ] 确认发布的是**最终 OG2 包**，不是测试包：SHA-256 = `5ae4dc9e09d2f6eaee6ac84f3990dde2f7bdcd137a07d32341957d389b521a86`
- [ ] 文件大小 = **757,480,856** 字节
- [ ] 至少在一台干净电脑上重新下载/校验一次
- [ ] 相机实测：4K 3840×2560、5.7K 5760×3840、Off 恢复、拍照/回放正常
- [ ] 已准备 **自己相机的 17 分区完整备份**，并验证可读
- [ ] 已准备 Multi + RP2040 救砖链路
- [ ] README、INSTALL、RECOVERY、FAQ、POST_PROCESS 校对
- [ ] 免责声明/版权/NOTICE 已放好
- [ ] Issue 模板已放好
- [ ] **法律决策**：是否在 Release 挂完整 DAT？
  - [ ] 挂：接受 Sony EULA/版权与 DMCA 风险；不称“开源”；不用 Sony logo
  - [ ] 不挂：只放构建说明/补丁/哈希；Release 说明改成“自行构建”
- [ ] 没有把 p1/eMMC 备份、序列号、个人路径放进仓库
- [ ] 仓库没有误提交 757 MB DAT；`.gitignore` 已排除

## B. 创建仓库

- [ ] 仓库名、About、Topics、License（GPL-3.0）
- [ ] 上传 README、docs、tools、LICENSE、NOTICE、DISCLAIMER
- [ ] 开启 Issues；添加模板；开启 Discussions（可选）
- [ ] 关闭 Wiki；设置 branch protection
- [ ] 置顶 “READ FIRST” Issue/Discussion

## C. 创建 Release

- [ ] Tag：`v1.0.0-og2`
- [ ] Title：`v1.0.0-og2 — A7 IV 三档 Open Gate（OG2 稳定构建）`
- [ ] Body：`GITHUB_RELEASE.md`
- [ ] Assets：`BODYDATA.DAT` + `SHA256SUMS.txt`
- [ ] 勾选 **Latest**；不勾 Pre-release（除非你想标 beta）
- [ ] 发布后从**未登录/另一台电脑**下载一次，校验哈希
- [ ] 确认 Release 页面在手机上也能正常显示（表格/警告块）

## D. 发布后

- [ ] 在视频/动态里放 **Release 链接**，不要放网盘二次打包
- [ ] 置顶评论：只支持 A7M4、刷前 6.02、先备份、5.7K 不能回放
- [ ] 监控 Issue：重复问题合并；删除误传的备份/个人信息
- [ ] 记录每次下载/安装反馈；出现变砖案例时**先停止推荐**
- [ ] 如收到 Sony/GitHub 通知：**不要争辩**，先隐藏/下架相关附件，保留记录，必要时咨询律师
- [ ] 如果决定改为“仅源码/补丁”发布：删除 DAT 附件，更新 Release 说明和 README 下载表

## E. 绝对不要

- [ ] 不要发布别人的 eMMC/p1 备份
- [ ] 不要发布相机的序列号、校准数据、个人日志
- [ ] 不要把 757 MB 文件提交进 Git
- [ ] 不要用 “Sony 官方”“解锁”“破解”“永久免费” 等描述
- [ ] 不要在未测试的机身上推荐
- [ ] 不要在用户没有备份/救砖链路时鼓励刷机
