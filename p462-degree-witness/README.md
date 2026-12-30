# 度数造图

需求证据：Penn State 图论课程以度数序列图化为教学内容；TU Berlin 课程同时讨论两判据；研究论文 prime gaps 的图化问题亦明确列出 Erdős–Gallai 定理。原创工具对输入度数独立判定并给出真实构造，而非只输出布尔值。

已核实参考：
- [Penn State MATH485 Graph Theory](https://roam.libraries.psu.edu/system/files/e-books/MATH485-Graph_Theory.pdf)
- [TU Berlin Graphentheorie 2021/22](https://page.math.tu-berlin.de/~felsner/Lehre/GrTh21/inhalt.html)
- [The sequence of prime gaps is graphic](https://link.springer.com/article/10.1007/s00208-023-02574-1)

打开 index.html，输入1–24项0至n−1的整数。Erdős–Gallai 独立检查总和与每一个 k；另以 Havel–Hakimi 降序剩余度选择，保持原编号。两判据必须一致，成功时按原输入编号核查度数。支持不连通简单无向图，无平行边、自环。失败时清除部分图见证，仅保留消元轨迹。所得见证未必唯一。

V0先行测试（缺模块红）。V1枚举所有n≤5的标号简单图建立确切可行序列集合，逐一检查全部相应输入度数及边见证；n24完全图边界。V2单文件交互与状态清除。V3真实离线浏览器双宽测试。
