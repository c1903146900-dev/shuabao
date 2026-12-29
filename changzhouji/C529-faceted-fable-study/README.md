# C529 《长昼纪》折面童话候选 — 独立美术研究，不是正式替换

基线稳定源码 C528 fc34f84bb26bbcbac8495dbdeedd8f8eeb086c06。from-C528.patch.gz SHA-256 041fabb8569326800c2140b8beb277a932b4b67fc7a9d2693067d2f01c088e4b。恢复稳定 C528，再 gzip -dc from-C528.patch.gz | patch -p1；node build.mjs；node lab/make-fable-qa.mjs dist。

实际自有游戏 WebGL2 引擎，原创平面法线低多边形人物和芽角兽、火团獾、水泡獭、部分真实森林树冠与地面；fableStudy 查询参数开启，不改默认稳定体素，后续内容开发继续 C528 除非明确批准。实际正常第三人称钟苔森林步行，随从跟随，切换相同测试存档的原体素并重登同地点，HP 45/45。独立森林竞技场可实际环绕、人物近景、三伙伴对照及步态输入；其中体素切换仅比较人物/伙伴，完整大世界同位置对照另测。作者参考 For The King 的大形体/平面法线/色彩气氛，没有复用原作资产、音效、地图、角色或 UI。

用户已收到四张真实游戏引擎截图。结论：低多边形伙伴轮廓潜力较好，但人脸、服装、场景统一与色彩没有明显整体胜出，不建议全盘换风格。仅做局部研究，不视为被接受的产品美术。targeted tests: fable-poly-study-check（4 actors, flat triangle normal, 72 animated poses, fallback records unchanged）、art-profile-isolation-check、coarse-travel-motion-check、battle-camera-framing-check、locomotion-check 通过。未在此候选上重新跑539个全部检查，C528 是完整回归的稳定版本。未改 C102 旧私有试玩。