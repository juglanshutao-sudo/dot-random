# 地脉观察站 · P70
双击 index.html 。三种地形，首次揭开安全，右键或触屏标雷。无猜不保证。逻辑提示仅用已露出线索和玩家的旗标；错误旗标可能产生错误提示。胜利条件：全部非雷格揭开。固定种子与首揭位置共同决定地图。
## 核实参照
- [Simon Tatham puzzle collection](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/index.html) ：同类益智游戏定位。
- [Tatham collection manual mirror](https://www.chiark.greenend.org.uk/~jharvey/puzzles/puzzles.html) ：邻域、空格扩展与无猜区别。
- [geda minesweeper rules](https://github.com/geda/minesweeper/blob/main/minesweeper-rules.md) ：首揭安全、旗标和败局规则；独立实现，未复制代码。
## 迭代与复现
V0 核心地图及提示测试，见 evidence/v0-test.txt。V1 土色网格与触屏模式。V2 加入种子、局部提示框、揭开扩展、结局。V3 node --test test.cjs、python build.py、CHROME_BIN=<Chromium executable> python browser_test.py；实际点击验证首揭、标雷、踩雷与推理，截图 evidence。作者测试待独立评审。

V0.1.1 独审发现非法种子时切换级别会留下旧棋盘；现清空/禁用旧局直到合法重开，实际种子显示于状态栏。浏览器复验空种子、级别、模式切换及零种子。
