# 风厉首层 · 重启前检查点（2026-12-17）

最新候选仍为 2026-12-16 的 20 项修复版，本检查点不改游戏代码或主分支。

- 工程：`Fengli_v13_Source_Delta.zip` 为相对 11 月 27 日 07 基线的源码增量；12 月 16 日两项后续修复另见 `early_recovery_guidance.patch` 和 `hex_keyboard_focus.patch`。增量不是独立完整工程，也不是可玩包。
- Windows：见 [重建说明](REBUILD_20_FIXES.md)。`Fengli_20Fixes_Rebuild_Kit.zip` 需搭配原 18 项候选 ZIP，恢复为一个可完整解压的 20 项候选 ZIP。未把 20 项 Windows ZIP 作为 GitHub 下载资产上传。
- 重建工具 SHA256：`096823811967bdbdbd7191bbe1a5fa3e4afce583148e47608b8edd3381775ae5`。
- 参考输出 ZIP SHA256：`4d2a0fdb1f013b6005ac19c89834310dabc59cc1c15dceb5c657be3b2876ca96`。若压缩库版本不同，以重建脚本校验的文件内容为准。
- 打包后的同一游戏资源已用 Linux 无窗口模式，从正常游戏入口验证一条完整 12 层路线并击败首层 Boss；Windows 实机尚未验收。
