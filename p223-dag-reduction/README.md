# 依赖去冗余（P223）
双击 index.html。输入1–24节点，起点终点为0起编号，不允许有向环或重复边。Kahn 检查DAG，逐边尝试删除并用BFS证实替代路径，末尾重新用最终保留边证实每条删除边的端点。保留边不可再删；DAG唯一传递约简，保持可达性。实现面向小图教学，不主张最高效，逐边BFS扫描边表。所有五节点按固定拓扑序的1024个DAG使用独立Floyd可达矩阵核验，逐条删除剩余边验证最小性及替代路径。
参考&需求：NetworkX API https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html；Aho/Garey/Ullman原始论文 https://epubs.siam.org/doi/abs/10.1137/0201008；ICALP2025论文列出依赖分析和调度用途 https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.92/LIPIcs.ICALP.2025.92.html。
V0 独立矩阵、最小性、环拒绝测试先红；V1 模型实现；V2 真实图形+最终路径；V3 双宽真实离线浏览器测试。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
