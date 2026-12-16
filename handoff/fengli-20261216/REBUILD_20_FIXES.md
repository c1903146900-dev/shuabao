# 风厉首层：两个界面修复的 Windows 可复现构建（2026-12-16）
这不是可直接游玩的 ZIP，而是小体积的离线重建工具和相关源码。需要先下载之前的 18 项 Windows 候选 ZIP，原样保留，不解压、不改名也可以。
1. 解压本工具包。
2. 安装或使用已有的 Python 3，在工具所在目录运行：
   ```
   python rebuild.py "旧试玩包.zip" "风厉首层-新版试玩.zip"
   ```
3. 把输出的新版试玩 ZIP 完整解压到新目录，双击 **开始试玩.cmd**。不覆盖旧 ZIP，也不关闭启动校验。
预期旧包 SHA256：aae391ddee5a3f18f7112e86f5eeca931535a89dd2cde3fe1d12dd9bd945099f。
本次云端 Python/zlib 生成的新版 ZIP SHA256：4d2a0fdb1f013b6005ac19c89834310dabc59cc1c15dceb5c657be3b2876ca96。
其他 Python/zlib 组合的压缩字节可能略不同，但所有解压文件内容、内部 PCK SHA256 06fb9bd3925904c7f9f9e569d124f09a9ad513412408c4aa6a99c6811d23422f 和启动器校验必须一致，由重建工具检查。
新版新增：前期低血补药引导、小窗口海克斯键盘焦点修复。Windows 实机未验。原 Windows EXE、bootstrap、许可证原样从旧包拷贝；只换游戏资源、对应校验和以及说明文件。
