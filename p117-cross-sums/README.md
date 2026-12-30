# 交叉算盘 P117
双击 index.html。四原创 Kakuro 交叉求和关卡，横竖连续组各自不重复、目标和固定。确定性生成完整填数，经部分和上下界和MRV完整枚举唯一，再公布题面。局部红色不代表所有全局矛盾均可诊断，完整搜索提示会检查全局。触屏数字键、键盘、撤销、擦除。
## 核实参照及需求
- [Nikoli Kakuro](https://www.nikoli.co.jp/en/puzzles/kakuro/)：原始规则。
- [Japan Bowl Nikoli Workshop](https://japanbowl.org/wp-content/uploads/2021/04/JB-2021-Nikoli-Workshop.pdf)：现实竞赛工作坊讲授组合数及交叉和，独立原创题。
- [Logic Masters India Nikoli selection](https://logicmastersindia.com/lmitests/dl.asp?attachmentid=22)：求和与不重复规则的公开活动说明。
## 迭代
V0 生成/搜索、行列覆盖约束及Node测试；V1 黑格斜线及数字面板；V2 局部红错、提示及撤销；V3 实浏览四关全部填对、重数/死路拒绝、双屏离线。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。
