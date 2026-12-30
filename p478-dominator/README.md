# 必经之树

实际需求：编译器的全局分析、控制流与SSA依赖支配关系。Cornell CS6120 明确介绍直接支配树与集合固定点；Cooper 等研究迭代算法；WPI 编译器课程亦讲解前驱相交。原创工具支持具体图及同步迭代轨迹。

核实参考：
- [Cornell CS6120 Global Analysis & SSA](https://www.cs.cornell.edu/courses/cs6120/2020fa/lesson/5/)
- [Cooper, Harvey, Kennedy: A Simple, Fast Dominance Algorithm](https://www.cs.tufts.edu/~nr/cs257/archive/keith-cooper/dom14.pdf)
- [WPI Compiler Module 7 CFA](https://web.cs.wpi.edu/~kal/courses/compilers/module7/mycfa.html)

打开 index.html：1–16节点、有向边、入口。先计算可达集，过滤不可达前驱；Dom(entry)={entry}，其他可达点初始化为可达全集，并同步相交至稳定。最终直接支配者是在所有严格支配者中被其他严格支配者支配的唯一点。根无直接支配者，不可达点显示“不适用”。自环、有向环允许，重复边去重。原图与直接支配树分别绘制，后者的边不代表原图存在该边。

V0测试先行红；V1真实450组有向图的独立删点可达性判据（对每个可达终点检查所有顶点删除后是否仍能到达），直接支配树、循环、自环、不可达链边界；V2单 HTML 与逐轮切换；V3真实双宽离线浏览器。
