# P880 树上定额连通选点

恰选 k 个形成连通诱导子树的顶点，最大化权重并重建。直接双击 index.html，全离线，无依赖。

## 范围及需求
固定根只是后序方向。所有连通诱导集合恰有一个最高点；定义包含u的连通后代集合，逐子树选择零或一个包含子根的连通集。再比较全部最高点；负权不可把必选顶点代价抹零。O(nk²)转移另计见证复制。不同于P864独立（不相邻）和无限制路径。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://karthe.web.engr.illinois.edu/courses/ie511/lectures-sp-25/lecture-19.pdf —— 最大权子树与网络连通决策
- https://www.cs.cmu.edu/~yangp/15-451/lecture5.pdf —— 树DP与定额合并
- https://courses.grainger.illinois.edu/cs374al1/fa2026/lectures/tree-dynamic-programming.html —— 树动态规划教学

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：6点树，定额3

作者自验不能代替独立评审。
