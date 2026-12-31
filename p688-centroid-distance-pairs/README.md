# 树质心距离对
实际需求：CSES Fixed-Length Paths II要求计数区间长度路径（此项目限定1至K）；区别P608求全部距离和。
- https://cses.fi/problemset/task/2081/ 原题需求。
- https://usaco.guide/problems/cses-2081-fixed-length-paths-ii/solution 质心分解计数。
- https://activities.tjhsst.edu/sct/lectures/2223/2023_02_23_Centroid_Decomposition.pdf 质心平衡与路径递归。
简单无权树1–200点，K整数0–200，仅不同无序节点对。各分量选质心，用排序双指针计距离之和≤K的全部候选，扣同支候选，再递归分支。阶段贡献相加，不重复。
V0先写独立全点BFS和质心平衡/累计验证，缺模块红；V1 875个合成树/K组合，独立BFS计数、各阶段贡献、质心分支平衡；V2显示阶段和贡献，V3实际离线双宽、K=0/全对、200点、错误及陈旧状态测试。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
