# 阶序石板 P165
双击 index.html。Futoshiki原创4/5阶不等式拉丁方，给定数字不可改，行列 1–N 各一次且全部相邻严格不等式满足。随机重排拉丁方选取不等关系，再逐一尝试删给定值、枚举确认唯一。MRV行列/不等式约束搜索提示，擦除/撤销。
## 核实参照
- [Puzzler Futoshiki rules](https://www.puzzler.com/media/puzzles/samples/Futoshiki.pdf)：行列、不等号说明，未复制题目。
- [Mathematics of Number Puzzles](https://shayj.uk/files/2021-07-23-number-puzzles.pdf)：拉丁方、不等式及线索组合的研究需求。
- [Unequal overview](https://www.ossblog.org/unequal-complete-latin-square-puzzle-game/)：玩家规则和相邻不等线索。
## 迭代
V0 原创生成/解枚举及Node测试；V1 交替数字/不等式布局；V2 可编辑标记、冲突、全局提示/撤销；V3 实浏览四关全部完成、错误提示、1440/320离线截图。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
