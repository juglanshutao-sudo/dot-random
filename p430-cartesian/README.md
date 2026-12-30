# 区间最小值之树

单调栈构建稳定Cartesian树，用共同祖先解闭区间最小值。

栈中值非降序，遇严格更小值弹栈；等值保持左端优先。中序遍历复原原数组位置；任意闭区间的最小值索引为两个端点的LCA，本实现沿父路径查询而非额外预处理。-1代表无节点。数组1–100安全整数。

公开需求：MIT高级数据结构与CMU竞赛课程均明确教授RMQ/LCA转换。

核实参照：
- https://courses.csail.mit.edu/6.851/spring07/erik/L16.pdf
- https://contest.cs.cmu.edu/295/s20/tutorials/lca.mark
- https://courses.grainger.illinois.edu/cs598tmc/fa2023/notes/lec08_25_23.pdf

V0 先写 oracle 测试（缺模块失败），V1 实现通过 Node 测试，V2 离线入口构建，V3 实际 Chromium 双宽操作证据。运行 node --test test.cjs 与 node build.cjs。