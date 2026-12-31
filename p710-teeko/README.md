# P710 四子棋场
需求：公开规则及双人游戏历史，离线共享设备对弈；无 AI 或联网需求。不同于 P422 三子移动及 P566 九子棋，5×5、每人4枚、44种直线/小方形胜形、无吃子。
- https://gamecatalog.org/game/34107/rules — 1952 原版规则，八邻域移动、小方形胜利。
- https://boardgamegeek.com/boardgame/9138/teeko — 公开桌游条目。
- https://richardjames.org.uk/hchlogic/teeko.pdf — 双人教学版规则与和棋。
实现：枚举方向与2×2小方形，共44个合法胜形；放置、移动、落子非法保护，撤销、重置、双方同意后和棋。无原版计分赛制，单局胜负。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。

## 可复核阶段
V0：隔离的无核心实现夹具执行当前验收测试，确定会失败（回溯构造，非先前历史日志）；V1：核心模型验收；V2：规则、几何或独立数值验证；V3：真实 Chromium 禁外网，分别1440/320宽度交互、无横溢和脚本异常、截图。各阶段输出见 evidence/。
