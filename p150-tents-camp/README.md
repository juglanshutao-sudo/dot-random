# 林地扎营记 P150
双击 index.html。四原创 Tents & Trees 关卡。帐篷与树需正交一一匹配（不意味着一个帐篷只能邻一棵树），两帐篷八邻不接触，行列人数符合。随机不接触帐篷，分别分配邻接树，再穷举匹配并以帐篷集合去重验唯一。草地标记排除，提示保留明确标记，撤销。
## 核实参照
- [Simon Tatham Tents](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/tents.html)：配对与行列规则。
- [Puzzle Genius Tents](https://puzzlegenius.org/tents/)：边和角接触限制。
- [Teaching Constraints through Logic Puzzles](https://www.cs.bme.hu/~szeredi/nlp/Teaching_Constraints_through_Logic_Puzzles.pdf)：真实约束编程课堂帐篷作业需求，未复制题面。
## 迭代
V0 配对、邻接、行列枚举、唯一验证与Node测试；V1 树/营地/行列提示格；V2 草地、冲突、完整搜索、撤销；V3 真实浏览四关完成、错误草地提示及移动离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
