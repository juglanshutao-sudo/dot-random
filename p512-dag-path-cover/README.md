# 路径接班簿

需求证据：Duke COMPSCI309s 明确讨论 DAG 顶点不交最少路径覆盖到二分匹配的归约；Jeff Erickson 算法教材给出严格证明；NUS 竞赛编程材料提供匹配路径覆盖的实际动机与图示。原创系统展示真实匹配增广、实际路径以及独立非匹配算法核查。

核实参考：
- [Duke COMPSCI309s flow notes](https://courses.cs.duke.edu/compsci309s/spring14/notes/flow.pdf)
- [Jeff Erickson Algorithms, §11.5 Disjoint-Path Covers](https://jeffe.cs.illinois.edu/teaching/algorithms/book/11-maxflowapps.pdf)
- [NUS Competitive Programming 2](https://www.comp.nus.edu.sg/~stevenha/myteaching/competitive_programming/cp2.pdf)

打开 index.html，1–12节点、直接有向边，以 Kahn 拓扑验证 DAG，不限编号大小关系。去重原边，拒绝自环与有向环。拆为左右两份，原边 u→v 变 L(u)→R(v)；通过逐左点增广路最大匹配。以无匹配入边的原点作为路径起点，沿匹配出边依次走；孤点单路径，验证每个顶点恰一次且路径每个相邻边真实存在。最少路径数 n−匹配数。不是可重复顶点的路径覆盖，也不添加传递闭包边。独立枚举每个可能路径的顶点集合，按非重叠文法做子集分拆DP，检查路径数最优。

V0先写测试红；V1实际420随机拓扑标签 DAG，独立所有选边子集的入/出度≤1最优数枚举，校验路径不相交和原边，n12完全/空图边界；V2单HTML实作及陈旧输出清空；V3双宽真实离线浏览器。
