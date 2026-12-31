# P677 黑白寻线
需求：短时逻辑练习，原创四关，无联网或订阅，点击端点、撤销、明确错因。打开 index.html。每个黑点与白点一对一横竖直连，线段不能穿过其他圆点，交叉或重叠。已连点可取消连线。四个5×5 原创关卡，每关5对。
- https://worldpuzzle.org/wp-content/uploads/2026/09/WPC2024_IB_v2.1.pdf#page=67 — WPC Shirokuro Link 规则。
- https://cdn.htmlgames.com/DailyShirokuro/index.html — 公共玩家需求与黑白横竖、不交叉规则。
- https://gamezipper.com/shirokuro/ — 规则包括圆点阻挡。
V0 缺核心红测；V1 JS 增量检查；V2 独立 Python 全排列每关120种，检查各段坐标集合互斥，唯一解；每关额外候选边3–4。V3 实际 Chromium 两宽逐关手动连接、胜出、撤销、重置。复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。原创关卡数据和图形。
