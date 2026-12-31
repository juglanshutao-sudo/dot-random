# 全局最小割
需求：Princeton Algorithms实现无指定端点的加权无向图全局最小割，学习最大邻接搜索和合并，与过去指定源汇流量问题不同。
参考：
- https://www.cs.dartmouth.edu/~ac/Teach/CS105-Winter05/Handouts/stoerwagner-mincut.pdf 原始论文。
- https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/GlobalMincut.html 实现接口和割定义。
- https://www.cs.tau.ac.il/~zwick/grad-algo-1011/gmc.pdf 课堂讲义。
输入2–14点，非负整数权、无向简单图，可不连通。每阶段贪选最大邻接权，记录最后点代表的割，并将末两点合并。输出原图两侧和跨边证书，非负权且无分区空集。
V0独立枚举割测试先行，缺模块红；V1实现360个2–10点确定性生成图的独立枚举割最优和跨割权重核对；V2加入每阶段加入顺序和合并组的解释；V3离线真实双宽和错误/空图/陈旧清除。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
