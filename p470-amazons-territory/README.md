# 方寸围地
双击 index.html，原创紧凑5×5 Amazons 同屏双人变体。两棋子每方，浅绿先手。每回合移动一棋后式棋子（空格直线、正交或对角，不能穿越障碍），然后从新位同样选空格永久封锁；起始空位可封锁。只完成两步才切换玩家，支持取消半回合和撤销上一完整回合；无合法移动一方输。移动路径必然可回到旧位，所以任意合法移动至少有一合法封锁目标。每回合封闭一空格，最多21回合。仅抽象棋规则，无现实装置。
## 核实参考与实际需求
- [Little Golem Amazons rules](https://docs.littlegolem.net/games/amzn/) 棋后移动、起点也可封锁。
- [BoardGameGeek Amazons](https://boardgamegeek.com/boardgame/2125) 正式棋型与在线玩家群。
- [ICGA Amazons](https://wiki.icga.org/index.php?title=Amazons) 任意棋盘尺度，双步回合及组合博弈挑战。
- [Gathering 4 Gardner educational game](https://www.gathering4gardner.org/the-game-of-amazons/) 抽象策略与学习需求。
## V0–V3
V0 先写规则终局和独立100局验证，无模型红灯；V1 阻挡射线规则；V2 独立全格扫描校验每步合法性与空格严格下降100局；V3 双宽实际21完整回合、取消半回合、封锁起点、终局撤销及重开。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
