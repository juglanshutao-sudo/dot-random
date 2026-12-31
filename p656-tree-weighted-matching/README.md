# 树最大权匹配
真实需求：UIUC CS473作业明确要求任意正负零边权树最大匹配；本工具展示两状态DP和合法边见证，不是P397一般二部匹配或P624节点独立集。
- https://jeffe.cs.illinois.edu/teaching/algorithms/hwex/f24/hw/f24-hw3.pdf 加权树题和正负权范围。
- https://courses.grainger.illinois.edu/cs374/fa2018/homework/hw6.pdf 树匹配DP课堂要求。
- https://www.arl.wustl.edu/~jon.turner/gads/graphAlgorithms/match/match.html 加权匹配整数规划与每节点最多一边。
根0，free/blocked区分父边占用，blocked只取各子树free，free可选至多一条子边。空集合法，负权不强制选，平局优先不选。节点1–60，整数−1000至1000。
V0独立全部边子集测试先行，缺模块红；V1实现520个1–13点合成树的全部边子集枚举对照，核对选中边互斥及权重；V2两状态表和原始匹配证书；V3真实离线双宽，负权、单点、不连通、输入清陈旧。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
