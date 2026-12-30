# 六角通路
Hex规则：红左右、蓝上下，六邻接，红先且不换手颜色（无swap）。3×3双人或蓝AI（按按钮行动），完整确定性minimax；4×4仅双人。BFS检查连接，独立并查集对全部3^9=19683状态逐一比较两色判胜及满盘无平局。实际交互测试两种AI/双人及4×4胜负。非赌注。
- [University Edinburgh规则和公开游戏](https://webhomes.maths.ed.ac.uk/~csangwin/hex/index.html)
- [Hex策略指南与公开对局需求](https://mseymour.ca/hex_book/hexstrat0.html)
- [Edinburgh课程题板](https://webhomes.maths.ed.ac.uk/~csangwin/hex/HexCrossBoard.pdf#page=2)
V0红；V1BFS及独立并查集、minimax；V2棋盘/撤销/AI；V3双宽实际胜负。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
