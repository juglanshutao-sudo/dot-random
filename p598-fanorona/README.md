# P598 进退猎阵 v0.1.0
需求：本地双人传统 Madagascar 棋，练习不同于跳吃的接近/后退吃整列及路线限制，触屏明确选择。
实际网页参考：
- https://www.mindsports.nl/index.php/the-pit/528-fanorona — 进退吃、方向限制、传统多尺寸
- https://ap-south-1.ultraboardgames.com/fanorona/game-rules.php — 有吃必吃、可选继续、双捕二选一
- https://fanorona.thibault.org/android/help/index.en.html — 再访旧点限制、方向、双捕UI
- https://mindsports.nl/index.php/side-dishes/interesting-games?start=15 — 小棋盘 Dimy 传统版本
本实现明确5×5小型变体（非9×5）：正交线及偶 parity 对角线，中心空，其余对称配12子，米先。沿线一格进或退，接触敌连续列捕获；同一动作两种都可仅择一种；有吃必吃；捕后同一棋可继续捕或停止，不得同方向连续且不能再访问本回合路径旧点；只在无吃时走普通步。吃尽或困住对方立即胜，60移动步未吃或三次完整局面同方轮到则和。撤销单动作。
V0 模块缺失红测；V1 核心；V2 独立邻点枚举和几何方向捕列校验150随机终局，3723动作、进1565退798、428双选状态、1061连捕状态，61/88/1胜负和。V3 真实 Chromium1440/320双方终局重放（19/17动作），实际双捕选择按钮、撤销、重置、无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
