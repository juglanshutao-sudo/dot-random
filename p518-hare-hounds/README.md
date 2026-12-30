# 十一点追逃
双击 index.html，十一点经典 Hare and Hounds 同屏双人棋。三犬起点为左端和第二列上下两点，兔右端。图以五列、内三列三行构成，水平竖直邻接及指定斜线（格坐标和为奇数的节点之间斜邻）连接，中心8边。犬方先走，犬可同列上下或向右一邻点，不可退左；兔可沿图线任意方向一步；不得叠子。兔横坐标严格小于所有犬即逃脱；兔无合法一步则犬胜；犬连续10次同列移动兔胜（若第10次已困死兔则犬优先胜），犬无合法行动也判兔胜。犬前进后停滞计数归零，兔行动不改变计数；支持撤销完整回合。
## 核实参考及实际需求
- [UC Berkeley GamesCrafters Hare and Hounds](https://gamescrafters.berkeley.edu/games.php?game=hareandhounds) 对应图、运动及追逃组合博弈教学。
- [Math.com Hare and Hounds puzzle](https://www.math.com/students/puzzles/hare/hare.html) 经典10次竖移兔胜与逃脱规则。
- [BoardGameJoin rules](https://boardgamejoin.com/en/games/hare-and-hounds/rules/) 同列/右移、指定斜线，十竖移规则变体及玩家需求。
- [MathCommunities Hare & Hounds](https://mathcommunities.org/hare-hounds/) 学习与策略需求。
## V0–V3
V0 先写节点、移动、逃脱/夹困/10竖移与200随机局测试，模型缺失红灯；V1 生成图并核心规则；V2 独立硬编码11邻接表及随机完整局，4606实际步，198兔胜与2犬胜（仅随机策略，不代表理论胜率）；V3 浏览器双宽各实际双终局、撤销重开和移动高亮/触控尺寸。复验 node --test test.cjs; node replay.cjs; python build.py; CHROME_BIN=... python browser_test.py。
