# 图的远近谱
UMass Lowell的图连通章节、Sage图距离文档与Georgia Tech算法报告分别强调离心率/中心、双扫下界、全源BFS直径计算。面向课堂复核小型无权简单图，1–14节点0起编号。精确全源BFS距离表，每个连通分量独立半径/直径/中心和最短路见证。不连通时全局不定义。双扫从指定点到最远点再扫，最远点并列取编号最小，只是起点所在分量直径下界（树上精确）。反例0,1相连且各连2,3，0出发的最远最小编号1，双扫值1而真实直径2。邻接矩阵实现 O(n³) 上界，非大图优化。
## 迭代
V0 先写独立Floyd-Warshall及分量指标和见证核验，缺模型失败；V1 420种子图n1–14、五种密度与反例，距离矩阵及见证一致；V2 可编辑边表、种子、图、分量及距离色表；V3 真实离线1440/320，反例/不连通、完全图上界、无效、修改清旧状态，截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://faculty.uml.edu/klevasseur/ads/s-Connectivity.html — 图的距离与离心率、半径和中心。
- https://sporadic.stanford.edu/reference/graphs/sage/graphs/distances_all_pairs.html — Sage 两遍 BFS 下界与精确方法。
- https://math.gatech.edu/node/32841275 — 全源 BFS 作为精确直径基线研究。
