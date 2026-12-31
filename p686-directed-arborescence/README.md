# 有向最小根树形图
研究和教学需求：指定根的最小权有向生成树，不等同无向MST或最大流；Princeton课件讨论环收缩。
- https://nvlpubs.nist.gov/nistpubs/jres/71B/jresv71Bn4p233_A1b.pdf Edmonds1967原文。
- https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsII.pdf 最轻入边与环收缩。
- https://homepages.cwi.nl/~lex/files/agtco.pdf 最优branching讲义。
1–24点，整数权−1000至1000，简单有向图。先检查根可达；不可达显式无解。循环选最轻入边、收缩一个环、调整进入成本并递归，展开时删除被外部入边替换的环内边。实际选边原编号，不只计算权重。
V0独立枚举每个非根可能入边组合先行，缺模块红；V1 245个1–7点生成图独立枚举对照，检查不可达、根可达、恰n−1边、入度与成本；V2分阶段显示超节点、环及原边见证；V3实际离线双宽、负权、改根不可达、错误及陈旧清除。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
