# 连群行动线
双击 index.html，原创6×6 Lines of Action 紧凑同屏双人棋。浅绿先手，双方各8枚。棋子必须沿整条横竖斜线双方棋子总数（含本棋）恰移动该步数；允许跨己方，不跨敌方；只可在空格或敌子格落子（吃子）。每方全部棋子形成一个八邻连通群则获胜；若一次行动后双方均连通判和（采用 ICGA 规则变体，非部分商业版本的行动方赢）；相同棋面且同方行动第三次出现亦和。无合法移动可让步，非自选行动；不设100步未吃子和棋，本作采用明确三次重复条件；撤销完整状态含重复计数。6×6开局不等于标准8×8 LOA。
## 核实参考和真实需求
- [ICGA Lines of Action rules](https://icga.org/icga/games/Loa/) 同时连通判和、三次重复与变体解释。
- [Little Golem LOA rules](https://docs.littlegolem.net/games/loa/) 连通及线计数规则、两种同时连通判定传统。
- [UC Berkeley GamesCrafters](https://gamescrafters.berkeley.edu/site-legacy-archive-sp20/games.php?game=linesofaction) 公开组合博弈研究与规则。
- [Utrecht LOA variants](https://webspace.science.uu.nl/~bodla101/d.gam/linesofaction.html) 无可行步让步和变化开局。
## V0–V3
V0 先写方向计数、穿越与连通测试，无模型红灯；V1 实现快速整线计数、胜负、重复与让步；V2 独立全起终点坐标共线计数、组件合并法，80对局最多160步，检查5426步，79局在界限内终止（1局截断，非宣称游戏一定有限步结束），同时连通判和、三次重复和非法让步；V3 双宽实际13步完整回放（生成器固定扫描种子 0–99，最短终局种子91）、吃子量核对、胜负撤销及重开。复验 node --test test.cjs; node replay.cjs; python build.py; CHROME_BIN=... python browser_test.py。
