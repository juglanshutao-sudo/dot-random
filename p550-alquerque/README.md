# P550 古棋交锋 v0.1.0
需求：历史跳吃棋盘在手机上体验强制捕获与连续跳跃策略，本地双人。
参考（网页核实）：
- https://ludii.games/details.php?keyword=Alquerque — 历史棋盘、12子、跳吃
- https://www.mastersofgames.com/rules/alquerque-rules.htm — 现代强制捕获变体及非最大吃子
- https://jpneto.github.io/world_abstract_games/alquerque.htm — 历史规则不唯一
- https://www.eliwhitney.org/sites/default/files/Alquerque.pdf — 连续跳捕规则
明确变体：5×5点阵，所有正交边、偶奇和为偶的斜线点相连。每方12子，中心空，米先；所有棋全方向沿线一步，不升王。有吃必吃，可择任何捕获路线，不要求最大数；相同棋可继续捕获则必须连吃，被捕立即移除。吃尽或使对方无合法步胜，完整回合局面（含轮到哪方）三次重复和棋。现代应用选择，非唯一历史规则。撤销单次步或跳。
V0 模块缺失红测；V1 核心；V2 独立显式边集合与中点/对称终点搜索核验120固定随机终局、4631步、446连续跳阶段、48米胜70蓝胜2和；V3 真实 Chromium 1440/320 双方胜局实际重放（25/19步）、强制连吃、撤销、重置，无溢出。随机策略非棋力。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
