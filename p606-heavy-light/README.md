# 重链路径仪
MIT高级数据结构课程、KIT树算法讲义和TJHSST编程资料讨论重轻链分解与在线更新/查询。固定根树0，1–40节点，每行父编号和值，允许任意合法无环编号树；值绝对值≤100万。DFS求大小及重儿子（最大子树，同分编号最小），优先重边线性化使每条链连续。线段树点更新和路径和，跨链每次跳深链顶的父节点，最后同链区间。核心路径O(log²n)、点更新O(log n)；展示完整朴素路径和状态另计。只节点权与固定拓扑，不同于单独线段树和树最小覆盖。
## 迭代
V0 先写独立图邻接BFS找路径、逐节点累加、检查区间覆盖无重复及更新的断言，缺模型失败；V1 4800种子查询（n1–40，5个树/长度，24查询含点更新）；V2 可编辑树、在线更新和链标记/区间/节点表；V3 实际离线1440/320，手算25更新为37、无效/循环/端点、40节点极值、清旧和截图。node test.cjs; node build.cjs; CHROME_BIN=实际Chrome python browser_test.py。
## 核实参照
- https://courses.csail.mit.edu/6.851/spring21/lectures/L19.html — 重链及路径聚合需求。
- https://scale.iti.kit.edu/_media/teaching/2023ws/slides_tree.pdf — 树路径跨链区间查询。
- https://activities.tjhsst.edu/sct/lectures/1819/2019_3_15_HLD.pdf — 子树重轻、路径和实作教学。
