# P629 乡间环路 v0.1.0
需求：手机触屏中练习区域路径约束、连通和跨边界排除；非只画任意闭环。
实际参考：
- https://www.gmpuzzles.com/blog/2021/04/country-road-by-ashish-kumar/ — 标准区域规则
- https://www.cross-plus-a.com/html/cros7ctrd.htm — Nikoli谜题、未用相邻限制
- https://rollforfantasy.com/puzzles/country-road.php — 画环和实际思路
一条横竖不断裂非自交单环，每个粗边区域恰有2次跨界边，即进一次出一次，数字区经过格数必须匹配，无数仍必须经过。任何未用格若正交相邻须同区。四个原创4×4、含无数字区、10–14格环；画线两点切边，×仅辅助未用标记，真实判定按边，提示清错误后加一边。
V0 模块缺失红测；V1 规则；V2 Python 先枚举所有4×4简单环，生成连通区域再筛唯一并删除线索；JS独立枚举白格子集及Hamilton环，一致唯一。V3 1440/320真实四关逐边绘制通关、辅助×、撤销/提示、无溢出。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
