# 长昼纪 · 独立工程备份

此目录只备份原创游戏工程，独立于刷宝等其他项目。C381 是当前已验证基础备份；非正式发布，不是完整游戏。

## 恢复 C381
- 下载 C381/source-recovery.tgz、C381/audio.tgz.part-00、C381/audio.tgz.part-01。后两件是同一个原始音频归档因上传大小限制分成两部分，不是不同游戏包。
- Linux/macOS：在下载目录执行 `tar -xzf source-recovery.tgz`、`cat audio.tgz.part-00 audio.tgz.part-01 > audio-assets.tgz`、`tar -xzf audio-assets.tgz`。
- Windows PowerShell 可使用 `tar -xzf source-recovery.tgz`，用 CMD `copy /b audio.tgz.part-00+audio.tgz.part-01 audio-assets.tgz`，再 `tar -xzf audio-assets.tgz`。
- 进入解压出来的 changzhouji 目录，执行 `node build.mjs`，生成 dist/。运行静态 HTTP 服务即可本地试玩。
- 包含工程源码、原创音频、回归测试及历史几何测试基准；不含用户存档、凭据、账户配置或网站身份信息。C381 395 项回归通过，并有实际地图验收记录。

## SHA256
source-recovery.tgz 4967e21e25dbf9c6b4096ee5f9d8fc155c73c9e6bd5b26ae9d668ec9c06c66f8
audio-assets.tgz e1d9465d875fa5c0f851c488c1f0ffcfc240abb25d607003ebe877dc27576fc9
part-00 d6ca8ce2f30239bbbcb04098b042e99809e3513e5470c4dc1efd9e88be87df5f
part-01 9e71af3ebf5f1837acb93dacf6fc669022d2b987a24bfe1927132b77235cc632

## 更新到 C384（最新已验收开发源码）
先按上述恢复 C381，然后把 `C384/from-C381.patch` 放在工程父目录，进入 `changzhouji`，运行 `git apply ../from-C381.patch` 和 `node build.mjs`。不需重新下载原创音频。补丁 SHA256：801660cccde22d4c591a93df12e056d52e82787cd2611d100e3e4d288784d639。C384 包含暮雾狐自然行为、星镜灯岛与赤阶渠谷有限契物奖励、地形查询性能改进；398 项源测试和具体流程真实浏览器验证通过。仍是开发备份，不是正式发布。

## 更新到 C385（契愿与藏品视听设计）
先恢复 C381，再应用 C384 补丁，最后下载 `C385/from-C384.patch` 至工程父目录。在工程目录执行 `git apply ../from-C384.patch` 和 `node build.mjs`。补丁 SHA256：`6b29b1f3b61a5f651a65ffeff0b2f1da0aeece8fc32e373bbf9338e4ac721c9e`。含原创观星台美术、三星/四星/五星差异化演出、实际藏品及装备和培养流程；桌面及 390×844 隔离测试通过，实际战斗治疗效果与存档恢复验证通过。仍为开发备份，不是正式发布。

## 更新到 C386（战斗技能卡与反馈）
依次恢复 C381、C384、C385，下载 `C386/from-C385.patch` 到工程父目录，进入工程执行 `git apply ../from-C385.patch`、`node build.mjs`。补丁 SHA256：`aa17af5b44b9c9691adeea535338fdb41b41a573e42ed39bf9ed3d920f3ffce4`。包含53种原创招式铭牌、统一风格的行动轴、目标、技能点、精确治疗及伤害预计、状态和实际防御反馈；400项回归通过，并实测1363×936、1280×720及390×844真实遭遇流程。未发布，旧版试玩不变。音效调用验证不等同听感验收。

## 更新到 C387（战场镜头及窗口适配）
先恢复 C381、C384、C385、C386，下载 `C387/from-C386.patch` 到工程父目录，进入工程运行 `git apply ../from-C386.patch`、`node build.mjs`。补丁 SHA256：`77b5e5b9d97c627449bf16b47bc1b7f799b0d4393c2d9fc814596a112429e4c4`。基于真实几何拟合桌面与竖屏野外战场，预留新命令栏空间；401项回归通过。实际浏览器 390×844 缩至 390×720 保持技能、目标与未扣点状态，确认一次才结算；普通遭遇三个生灵完整可见。大型阵容、回声石谷竖屏保留原镜头。未发布，非真机手机验收。

## 更新到 C388（旅行行囊与喂养）
依次恢复 C381、C384、C385、C386、C387，下载 `C388/from-C387.patch` 至工程父目录，进入工程运行 `git apply ../from-C387.patch` 和 `node build.mjs`。补丁 SHA256：`d675aa3ebd52568276bee716284c74376021a20091d78c1624b8dafe2a463c69`。原创统一物资册、8种精细物品展件、实际库存/用途、喂养目标与真实恢复及消耗预览分开；403项回归通过。实测桌面和390×844、选择未扣物资、确认一次恢复生命54→61且灯果8→7、返回保持选择、刷新数据持久。与契物馆真实衔接，原物理场景货架模型不变。开发源码，旧试玩未发布覆盖。

## 更新到 C389（地域商铺与真实交易）
依次恢复 C381、C384、C385、C386、C387、C388，下载 `C389/from-C388.patch` 至工程父目录，进入工程运行 `git apply ../from-C388.patch` 和 `node build.mjs`。补丁 SHA256：`e633962febfd7f08d275f9f797a425c7ba1c23e67f7a6725379cf1269c7c33a8`。五家既有地域商铺共享行囊视觉，挑选只预览实际价格、余额和库存；确认才按原规则交易，购买、一次性图纸、材料收购与满库存/余额不足限制保持。404项回归通过。实际浏览器验证暮铃镇橡木杂货铺和长夜萤灯铺，购买、出售、回行囊和刷新保持真实数据，窄屏页签切换窗位不变。开发源码，旧试玩未发布覆盖。
