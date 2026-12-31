# 可达闭包
课堂真实需求：USNA图搜索课程提出有向节点间是否有路径，关系闭包可用矩阵运算，不求最短权重，区别P160 Floyd。
- https://cusack.hope.edu/DAIADS/Content/Algorithms/Dynamic%20Programming/Warshall%27s.html?path=Problems%2FGraphs%2FTransitive+Closure Warshall阶段。
- https://www.cs.utexas.edu/~djimenez/utsa/cs3343/lecture19.html 传递闭包定义。
- https://usna.edu/Users/cs/wcbrown/courses/S18SI335/notes/05/notes.html 可达需求及矩阵图搜索对照。
BigInt每行1–64位，选择是否含零步路径，正长度模式仅环返回自身。重边合并。位测试、OR与BFS扫描不同运算类别；不声称速度优势。
V0先写独立逐源搜索，缺模块红；V1 336组确定性图（含1/32/33/64点、自反开关）独立搜索，逐对比较Warshall与BFS；V2矩阵颜色和实测计数；V3真实离线双宽、模式/边界/错误/陈旧状态。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
