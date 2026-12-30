# 蜂房密约 P85
直接打开 index.html。轴坐标六边格环，两个共享边且和为5的格子配成一对。四关由确定性伪随机值与原始匹配生成，经枚举确认唯一。检查提示使用完整匹配搜索，不保证纯局部推理。可拆配、撤销、重置。
## 参考
- [Red Blob Games Hexagonal Grids](https://www.redblobgames.com/grids/hexagons/)：轴坐标邻接。
- [MIT Algebraic Combinatorics](https://mitocw.ups.edu.ec/courses/mathematics/18-312-algebraic-combinatorics-spring-2009/readings-and-lecture-notes/MIT18_312S09_Lecture32-36.pdf)：完美匹配与铺砖。
- [MIT 18.433 homework solutions](https://math.mit.edu/~goemans/18433S09/ps1-sol.pdf)：公开实际练习需求，邻接铺砖转完美匹配；此工具是不同六边约束变体。
## 迭代
V0 核心枚举、生成器与单测 evidence/v0-test.txt。V1 六边SVG与选择状态。V2 拆除、撤销、死路检测与提示。V3 Chromium逐关实操至完成、窄屏、截图。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。
