# 距离矩阵折叠
合成有向图 (模型1–20点、UI1–12点)；边权整数±1e6，重复有向边拒绝、自环/空边允许。严格按前一阶段快照更新 Floyd d/next，不原地放大，有限中间整数绝对值≤2^20×1e6，在JS安全整数内。最终逐点负对角标识；若i可达任一负对角且该点可达j，则无有限最短路径(-∞)，不重建；不可达∞，其余next真实路径。阶段表红色仅最后阶段负环影响，其他阶段只是递推值。
## 验证
手算负边无环、局部可达负环及隔离点，自环/非法边；100固定随机图每源独立Bellman-Ford与可传播负环oracle，对每点对检查状态/最短成本/路径端点/边权和。三组Node与双屏实际浏览器。
## 参照/需求
- UIUC公开Floyd-Warshall讲义/练习 https://courses.physics.illinois.edu/cs225/fa2019/assets/lectures/handouts/cs225fa19-41-FloydWarshall-handout.pdf ：负边与负环练习。
- Princeton Algorithms https://algs4.cs.princeton.edu/44sp/FloydWarshall.java.html ：全源求解与路径重建。
- Cornell CS2112 https://www.cs.cornell.edu/courses/cs2112/2019fa/lectures/ ：Bellman-Ford与负环无有限最短路。
## 迭代
V0先写测试失败；V1实际递推及独立Bellman-Ford验证；V2阶段表和真实路径图；V3失效状态、负环范畴、双宽真实离线操作。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
