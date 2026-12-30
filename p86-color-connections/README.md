# 织线邮局 P86
双击 index.html。满格连接同色同号终点，不交叉、不跳格。四关以蛇形 Hamilton 路径起始，经确定性 backbite 端点重接扰动，再切分成互不交叉路径，确保可解。不声称唯一。点击式操作便于触屏；参考解下一格、可回退重画与撤销。
## 参照
- [Nikoli Numberlink](https://www.nikoli.co.jp/en/puzzles/numberlink/)：配对与正交路径。
- [Puzzler Numberlink guide](https://www.puzzler.com/puzzles-a-z/numberlink)：保证全部其他格利用且不穿线。
- [MoMath Nikoli meetup](https://momath.org/wp-content/uploads/2021/08/Nikoli-Puzzle-Numberlink-for-MOVES-Puzzling-Meet-Up-on-August-8.pdf)：真实数学交流活动中的解谜练习，未使用原题。
## 实际迭代
V0 生成器、完整覆盖及错误检验单测；V1 可触屏编号彩色格；V2 当前路径、截断、撤销/参考解；V3 真实 Chromium 四关双向完成、撤销与窄屏，日志截图 evidence/。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。
