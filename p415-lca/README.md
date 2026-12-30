# 祖先跃迁表

二进制提升找最近共同祖先；对齐深度后跳跃。

编号0…n−1，父表必须为一棵树；根的祖先表循环到自身仅用于跳跃，实际根路径终止。预处理O(n log n)（深度验证独立可能O(n²)），每查询提升O(log n)。

公开需求：CMU竞赛课程及Codeforces教程提供公开LCA求解需求。

核实参照：
- https://www.contest.cs.cmu.edu/295/s20/tutorials/lca.mark
- https://cp-algorithms.com/graph/lca_binary_lifting.html
- https://codeforces.com/blog/entry/100826/

V0 先写 oracle 测试（缺模块失败），V1 实现通过 Node 测试，V2 离线入口构建，V3 实际 Chromium 双宽操作证据。运行 node --test test.cjs 与 node build.cjs。