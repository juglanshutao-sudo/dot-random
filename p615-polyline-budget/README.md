# P615 折线预算赛 v0.1.0
需求：CAD路径/地图简化时常有固定顶点容量，比较 VW 与 RDP 同预算的有限几何误差、交叉变化，不用容差不一致混淆。
真实检索：
- https://research.lancaster-university.uk/en/publications/line-generalisation-by-repeated-elimination-of-points/ — VW 原论文
- https://onlinelibrary.wiley.com/doi/10.1002/9780470669488.ch2 — Douglas–Peucker 原论文
- https://mapshaper.org/docs/guides/simplification.html — 实用地图简化需求
- https://nettopologysuite.github.io/NetTopologySuite/api/NetTopologySuite.Simplify.VWSimplifier.html — 拓扑不保证
5种原创64整数顶点路径，8个相同预算含端点。VW朴素遍历当前邻点三角面积（双面积，为避免小数），用此前最小删除值作单调底；RDP预算变体每步选当前所有分段最大点到有限段距离并分裂，非容差模式；同分以原索引小者。操作数仅各自候选评估，不是同成本/时间。误差原顶点到简化折线最近距离有限统计，严格内交叉不含端点接触/共线重叠，非完整拓扑指标。
V0 缺模块红测；V1 预算/端点；V2 40组独立 Python Fraction 候选排序、检查数、几何指标和严格交叉全部核对，最大数值差3.55e−15。8点随机游走VW max10.6301、RDP6.0828，但波形VW9、RDP9.9846；严格交叉计数变化组VW10/40、RDP7/40（不能推论全局优于）。V3 1440/320实际各40配置，验证实际圆点数量、陈旧清除及无溢出。
复现 node test.cjs; node generate.cjs > evidence/raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
