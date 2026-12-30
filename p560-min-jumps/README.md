# 跃迁最短路
Brown CS16作业明确要求最少跳数和不可达处理；LeetCode原题是可达版，Assumption University讲义讨论最大前跳和可达性。这里处理1–80个0至1000整数，起点0、终点n−1；从i可以向前1到a[i]的位置，不越界。贪心扫描当前层可达的连续区间，记远端覆盖与每个新增位置的合法前驱。总扫描/新增覆盖各O(n)，前驱重建用O(n)空间。独立目标位置DP枚举前驱，对照全部距离与另一路径，O(n²)。对不可达为-1、单节点为0。没有负跳、后向边、随机或费用。
## 迭代
V0 独立显式图队列 BFS（逐边测试合法性）先写断言，缺模型失败；V1 1400种子数组n1–70，每个位置DP/贪心层与BFS一致，两个见证合法；V2 可编辑输入、层颜色、两条路径及各步表；V3 实际离线1440/320，典型、不可达、单元素、80步边界、错误、输入修改清除旧结果和截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://cs.brown.edu/courses/cs016/static/files/assignments/homeworks/hw3.pdf — 最少跳数DP作业及不可达语义。
- https://leetcode.com/problems/jump-game-ii/ — 原始问题的可达版和最大前跳规则。
- https://portal.scitech.au.edu/thitipong/wp-content/uploads/2022/01/Tana_Thanchanok_Jump-Game.pdf — 贪心可达性教学；此处扩展至最少层数。
