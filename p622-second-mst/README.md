# 生成树备选
Northeastern的MST教学提及备用连接及加边成环后删边，Illinois课程说明可枚举所有生成树，CP Algorithms给出一边交换次优方案。本工具研究固定MST以外的次优区别，而非P77比较基础MST。2–8节点、1–14条无向简单连通边、整数权绝对值≤1000。Kruskal固定同权输入序。对于每条非树边加入后，枚举其环上的原树边作为移除对象。不严格次优为不同树的最小成本，允许等于MST；严格次优仅选大于MST的最小权。小规模另用枚举所有n−1边子集+BFS连通性，核对两种目标与MST的精确值。若只有一棵树则均不存在；存在并列但没有更高权时严格次优不存在。输出任一见证，非枚举所有最优树或现实可靠性。
## 迭代
V0 写独立完全树子集枚举核验，缺模型失败；V1 420种子连通图n2–8，两类重复/宽权，三种目标一致，并列无严格备选、无连通边界；V2 三类树形和替换与核验计数；V3 实际离线1440/320，显式三角同权、负权树、断图、最大规模、清旧状态和截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://course.khoury.northeastern.edu/cs2510sp21/lecture32.html — 最小连接需求及环边替换性质。
- https://courses.grainger.illinois.edu/cs225/fa2019/notes/mst/ — Kruskal与全枚举基线。
- https://cp-algorithms.web.app/graph/second_best_mst.html — 次优一条边交换思路；本文明确同权情况下枚举所有环边并以全树枚举核验严格目标。
