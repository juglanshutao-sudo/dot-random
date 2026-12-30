# 逐根距离谱
CSES Tree Distances II和LeetCode 834题源要求树上每节点至全部节点的距离和，USACO Guide给出换根差分原理。本工具1–40节点，0起编号，无权树输入n−1条边并以DSU拒绝自环/成环/重复。任取计算起算根，后序算子树规模size与down距离和。沿父u到v只变化n−2size[v]（子树各减1，外部各加1），第二遍传递全答案。核心两遍O(n)，独立逐源BFS O(n²)另计。输出最小距离和节点（不是最大距离最小的中心），无权单位边数，不同于一般图直径(P559)或节点权重链求和。
## 迭代
V0 独立每根显式BFS及重根差分断言，缺模型失败；V1 400种子树n1–40，8200根答案与独立BFS一致；V2 可编辑边、任意起算根、各点距离柱及状态表；V3 实际离线1440/320，非零起始根答案相同、链手算平局、单点、循环无效、40点极限、修改清旧、截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://cses.fi/problemset/task/1133/ — 全节点距离和正式题源。
- https://usaco.guide/problems/cses-1133-tree-distances-ii/solution — 换根差分和子树递推。
- https://leetcode.com/problems/sum-of-distances-in-tree/ — 树上距离规格及单节点、六点参考例。
