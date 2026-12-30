# 树枝守点

需求证据：MIT 6.006 和 Yale 算法课程用树上的最小顶点覆盖演示结构 DP；RPI CSCI2300 实验明确要求线性时间树最小覆盖算法。原创离线工具将两状态、根选择和可核验见证合在一起。

核实参考：
- [MIT 6.006 Lecture 22 Structural DP](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/resources/lec22/)
- [Yale Dynamic Programming](https://www.cs.yale.edu/homes/aspnes/pinewiki/CS223%282f%292005%282f%29AllNotes.html)
- [RPI CSCI2300 Lab 7](https://www.cs.rpi.edu/~goldsd/docs/u20/lab7.pdf)

直接打开 index.html，输入1–24节点、根及无向边。严格检查边数、重复、自环、端点、连通、环。由根生成父子关系，后序计算 YES/NO，前序恢复覆盖。规模为两个根状态较小者。若父未选，子必选；若父已选，子取较小状态，同分不选。实际逐边核验见证与规模。无权树的最小覆盖，不用于一般图或其他目标。改变根可得到不同见证但最优规模不变。

V0测试先行红；V1真实360组随机树，与独立穷举每个顶点子集比较，并核验根不变性、24点链与星、非法输入；V2交互界面与失效清除；V3真实双宽离线浏览器。
