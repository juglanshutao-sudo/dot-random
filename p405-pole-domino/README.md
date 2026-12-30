# 双极格阵
双击 index.html，点骨牌任一端循环三态；提示、更改、撤销和重置。规则参考[Tatham magnets手册](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/magnets.html)、[Creighton教学版](https://bluebox.creighton.edu/demo/modules/en-puzzles/pages/magnets.php)、[OSS Blog玩法介绍](https://www.ossblog.org/magnets-solve-clues-avoid-touching-poles-puzzle-game/)（公开需求证据：教学版和实际游戏介绍存在）。原创固定4×4分块，编号及色彩原创、无外部资源。
V0 先写唯一性/循环测试，无实现红灯；V1 Python枚举四种布局所有3^8，按合法线索归组并选唯一的五磁铁关；V2 JS独立枚举验证；V3 实际四关循环、撤销/提示/重置及移动布局。复验：python generate.py （固定原始 levels.json）；node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。
