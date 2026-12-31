# 无根树同构
实际需求：RPI Lecture17讲授树同构并讨论程序作业；JGraphT有AHU无根树同构检查器。
- https://www.cs.rpi.edu/~moorthy/Courses/DA/Lectures/Lec17.html 两中心或一中心与有根约化。
- https://jgrapht.org/javadoc/org.jgrapht.core/org/jgrapht/alg/isomorphism/AHUUnrootedTreeIsomorphismInspector.html AHU无根实现接口。
- https://mathweb.ucsd.edu/~sbuss/ResearchWeb/treeisomorphism/paper.pdf 作者论文，树规范编码与同构理论。
简单无根无权树，每棵1–60节点，忽略编号。剥叶找中心，以各中心递归生成排序括号码，取字典序最小。字符串教学实现不宣称最优线性复杂度。输出同构判定，不提供节点映射。
V0先写独立全排列边集匹配oracle，缺模块红；V1 256组1–8点生成树/重编号树，全部排列判定并独立逐节点BFS离心率核对中心；V2剥叶层、规范码及双中心候选；V3实际双宽离线、不同构/单点/60点/非法图/陈旧状态。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
