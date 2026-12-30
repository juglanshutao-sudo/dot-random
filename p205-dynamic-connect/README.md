# 时线连通回滚
模型1–64节点、≤2000操作。无向简单图，+u v新边、-删除现存、?询问互通（允许同点）；重复加/删除缺边/自环更新拒绝。边活跃半开时间区间，分配线段树规范节点，DFS应用并按规模合并无路径压缩，到叶回答，回滚每个成功合并。同一原序列每问重新建立邻接表并BFS独立oracle。操作数分类非时间。
## 固定实验
20种子×2点数8/24×2长度80/240=80组；原始序列、活跃时间区间、各答案、合并尝试/成功/回滚、逐问实际重建边和BFS检查数 evidence/experiment.json。查询答案全部一致，另100独立生成序列复验，空/重复/非法删除/自连通检查。不同工作类型不宣称速度。
## 参照/需求
- USACO Guide Offline Deletion https://usaco.guide/adv/offline-del ：公开动态连通题/回滚训练。
- CP Algorithms https://cp-algorithms.com/data_structures/deleting_in_log_n.html ：活动区间/时间树和回滚。
- CMU 15-850 https://www.cs.cmu.edu/afs/cs.cmu.edu/academic/class/15850-f18/www/scribes/lecture03.pdf ：动态加删图和重建基线。
## 迭代
V0测试先写失败；V1实际结构/BFS及80组实验；V2输入和区间答案表；V3非法、失效、1440/320实际离线浏览器。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
