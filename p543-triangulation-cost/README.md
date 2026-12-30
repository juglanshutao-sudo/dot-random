# 凸多边形配线
教材中的最小权三角剖分教学与组合优化需求：UMD讲义、UT Austin讲义以及Middlebury几何研究主题均讨论凸多边形动态规划。本工具只优化新增欧氏对角线长（总边长相差固定原边界）。输入3–10个整数顶点、绝对值≤10000，按严格凸边界顺或逆时针排列，使用所有边的同侧检验拒绝交叉/凹/共线点。种子椭圆整数采样可复现。DP按区间分割，计算子区域内部线段并加两条新弦（若非原边界）。贪心从短至长取不交叉弦。取任意最优，非通用网格优化，没有速度结论。
## 迭代
V0 先建立独立非交叉弦子集枚举检查（Catalan计数），缺模型失败。V1 72种子凸多边形n3–8，DP与全枚举误差小于1e-7、贪心不低于最优，矩形对角线5。V2 实现任意合法输入与两个等比例视图；V3 实际离线浏览器双宽度、无效及边界输入、修改清除、截图。node test.cjs，node build.cjs；CHROME_BIN=实际Chrome路径 python browser_test.py。
## 核实参照
- https://www.cs.umd.edu/class/fall2017/cmsc451-0101/Lects/cmsc451-fall17-lects.pdf — 凸多边形区间递推。
- https://www.cs.utexas.edu/~djimenez/utsa/cs3343/lecture12.html — 最优三角剖分的子结构。
- https://cr.middlebury.edu/Mathematical%20Resources/Computational%20Geometry/dd.html — 需求、贪心与精确法差别。
