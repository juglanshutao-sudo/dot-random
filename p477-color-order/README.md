# 颜色先后实验台

需求证据：MIT 数学计算机科学课程以调度图说明图着色；Brélaz 原论文提出基于度与结构的启发式着色；JGraphT 的正式算法文档描述饱和度规则与非普遍最优。原创实验用真实可复现小图比较两种启发式，另外枚举准确色数。

核实参照：
- [MIT 6.1200J lecture 11, Graphs and Coloring](https://live.ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec11.pdf)
- [Brélaz 1979 原始论文 DOI 记录](https://dblp.org/rec/journals/cacm/Brelaz79.html)
- [JGraphT SaturationDegreeColoring 官方文档](https://jgrapht.org/javadoc/org.jgrapht.core/org/jgrapht/alg/color/SaturationDegreeColoring.html)

打开 index.html，1–9节点，输入简单无向边（重复边去重、自环拒绝）或用固定种子生成。固定度序按原图度数降序，编号升序；DSATUR 按已着色邻居不同色数降序，其次未着色邻居数降序，再编号升序。均选择最小可用正整数色。逐边核查三方案合法性。独立精确搜索逐 k 尝试全部规范化颜色分配，颜色重命名不会漏解；首次可行即最优。记录实际尝试分支数，不比较运行时间。

实验108组：n=5,7,9 × 密度25,50,75% × 种子1–12；DSATUR比固定度序少1组、多0组、同107组；固定度序107组最优、DSATUR108组最优。仅限定本样本，不声称 DSATUR 普遍更优或总是最优。原始输入边与三套见证及步骤 evidence/experiment.json，node experiment.cjs 重现。

V0先写测试并保留红；V1真实180组小图与独立穷举全部颜色赋值比较，基本图与非法输入；V2独立离线 HTML 可生成、核验并画出三图/选择轨迹；V3真实桌面/320px浏览器。
