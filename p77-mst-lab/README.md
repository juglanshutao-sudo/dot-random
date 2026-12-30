# 生成树切片
离线打开 index.html。输入图规模、种子、密度类型，滑动步进观测两种策略。图是连通的无向简单图，允许负权和重复权；断开图会拒绝（不是森林）。Prim全边扫描每轮找割边；Kruskal按权值排序和并查集。只报告候选检查计数，不以不同工作类型推断运行时间。
## 真实实验
24种子0–23、3图型、n=6/12，144个图的原始边及输出树、检查和比较计数保存在 evidence/experiment.json；node experiment.cjs 重跑。全部总权值相同；稀疏/稠密/重复权三组 Kruskal检查484/553/496，Prim检查7382/16135/7382，不包含排序成本且非性能等价比较。公开范围固定合成图非真实网络。35小图枚举所有n−1边子集作为独立参考。
## 参照
- Princeton Algorithms §4.3, https://algs4.cs.princeton.edu/43mst/ ：割边规则与并查集。
- MIT 6.046J Lecture 12, https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/4a7fdddff3bc419c70bb470106a1663a_MIT6_046JS15_lec12.pdf ：最小生成树形式与贪心选择。
- MIT 6.854 Notes, https://courses.csail.mit.edu/6.854/20/Notes/n01-fibonacci.html ：堆版与全扫描的复杂度区别；不套用堆版复杂度。
## 开发证据
V0 先写手算、穷举、非法图测试，未实现时失败（evidence/v0-red.txt）；V1 实现算法并测试；V2 生成图、图形逐步和比较面板；V3 加参数失效状态、双视口离线真实操作与证据。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者自测，不代替独立评审。
