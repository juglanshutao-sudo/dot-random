# 涟漪数阵
4×4原创四种连通房间布局，房内1..n各一次，同一行列相同数k间的格数≥k（坐标距离>k）。从合法完整解删除线索并枚举保留唯一；独立按房排列枚举完整全盘证实四关唯一，锁定题设。提示用唯一解一次纠正一格。
- [Nikoli原始规则](https://www.nikoli.co.jp/en/puzzles/ripple_effect/)
- [Wolfram Ripple Effect手算与计算机题目](https://content.wolfram.com/sites/19/2012/05/RippleEffect.pdf#page=1)
- [公开在线互动需求](https://ohmec.github.io/puzzles/ripple.html)
V0红；V1合法完整枚举和独立房排列；V2房边界/数字操作；V3双宽四关真实解完和撤销提示。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
