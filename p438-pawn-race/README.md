# 五阶突围
本地双击 index.html 运行的同屏双人 Breakthrough 5×5 紧凑变体。各两排，碧绿先手向上，深灰向下。每次一步正前空格、斜前空格或斜前吃敌子；不可正前吃子。抵达对方底线、对方棋子清空、或对方无合法行动胜利。无 AI 对手；撤销完整状态、选中提示与行动记录。每步总剩余前进距离至少减一（吃子亦降低），因此不会循环或无限对局。 
## 核实参考与实际需求
- [Little Golem Breakthrough rules](https://docs.littlegolem.net/games/brkthr/) 规则、原始和通用棋盘说明。
- [BoardGameGeek Breakthrough](https://boardgamegeek.com/boardgame/3825/breakthrough) 游戏竞赛历史及现有玩家社区。
- [Boardspace Breakthrough](https://boardspace.net/english/about_breakthrough.html) 在线对弈及玩法。
## V0–V3
V0 测试先写无模块失败；V1 规则核心；V2 独立全格对照合法移动、100种子实走终局以及严格下降势能；V3 双宽真实操作含29步完整对局、非法移动拒绝、终局后撤销及重开。原创 UI，5×5 轮流同屏，非标准8×8竞赛棋盘。
复验：node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
