# P798 少终端 Steiner 树

只连接指定终端，允许使用其他中转点降低总边权。直接双击 index.html，全离线，无依赖。

## 范围及需求
Dreyfus–Wagner 小规模子集 DP：对终端集合 m，先在同一点合并两非空真子集，再沿全点最短路径向其他根扩展；单终端初始化自身0。原始边ID组成见证联集，去环并剪非终端叶，成本必须等于DP。全点最短路径使用 Floyd，非负权。独立枚举包含全部终端的顶点子集，对每个诱导图直接 Prim，取连通子集中最小生成树代价，构成独立真值。注意只连接指定终端，不要求连接所有节点。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://onlinelibrary.wiley.com/doi/10.1002/net.3230010302 —— Dreyfus–Wagner 原始图 Steiner 算法
- https://www.cs.helsinki.fi/u/mkhkoivi/publications/stoc-2007.pdf —— 端点子集最优连接定义与递推
- https://people.engr.tamu.edu/j-chen3/courses/689/2006/presentation/meng2.pdf —— 后续研究及子集分解原理

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：终端0、1、2，经非终端3三条边连通

作者自验不能代替独立评审。
