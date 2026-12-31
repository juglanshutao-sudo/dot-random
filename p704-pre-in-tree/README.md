# 重建二叉树
真实需求：Cornell CS2110作业要求由前序中序重建树，用唯一标签证明结果唯一；MIT算法课程同一构造题。
- https://www.cs.cornell.edu/courses/cs2110/2026fa/lectures/lec16/ 树游历重建练习。
- https://courses.csail.mit.edu/6.046/fall03/handouts/pset4-sol.pdf 构造证明。
- https://www.cs.dartmouth.edu/~thc/cs10/lectures/0502/0502.html 唯一键及递归构造说明。
0–60个唯一标签、单标签1–12 Unicode码点、无空白，前序和中序集合一致。按前序取根、在当前中序区间定位；重复标签不支持，未声称重复必然无解或无唯一解。SVG中序位置布局，树形及重新游历前中后序见证。
V0先写独立生成树并遍历，缺模块红；V1 336个0–60点生成二叉树，原始结构逐节点完全一致及后序见证；非法集合、长度、重复、相互矛盾均拒绝；V2树形和区间表；V3实际离线双宽、60节点、空树、错误、陈旧状态。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
