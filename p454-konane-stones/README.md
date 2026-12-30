# 潮岩跳石
双击 index.html，原创同屏双人6×6 Kōnane 紧凑变体。棋盘交错填石，黑先移走黑中心/角落石、白再移正交相邻白石；从黑开始正交跳过异色棋石至后一空位，吃去被跳石。允许同一直线连续跳，也可在任意合法落点停下；不能转向、斜跳、走空步。无合法跳的一方输。6阶棋盘上直线最多连续两跳。点击己方棋石时高亮所有可落点，点击完成整回合；开局、捕获和终局均可撤销返回。每个回合移除至少一石，故必会终止。
## 核实参考和公共需求
- [Berkeley Konane 教学与博弈理论](https://math.berkeley.edu/~berlek/cgt/konane.html) 直线多跳和无合法移动输。
- [Bishop Museum 州级 Kōnane 竞赛](https://news.bishopmuseum.org/releases/bishop-museum-hosts-first-statewide-konane-tournament-in-modern-history) 真实文化传承与比赛需求。其开局采用固定中心双石；本作采用下方棋手可选中心/角落规则变体。
- [BoardGameGeek 规则及玩家社区](https://boardgamegeek.com/boardgame/8122/konane) 中心/角落开局、白邻接移石及可连续直线跳。
- [UW Playing Konane Mathematically](https://homes.cs.washington.edu/~mernst/pubs/konane-tr9524.pdf#page=2) 规则变体和组合博弈分析。
## V0–V3
V0 开局、多跳及100完整对局测试先行无模型红灯；V1 开局合法、直线捕获核心；V2 独立全格起终点枚举对照100种子实际终局及棋子数严格下降；V3 两种真实浏览器宽度21捕获回合完整对局、开局/终局撤销与捕获量验证。
复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
