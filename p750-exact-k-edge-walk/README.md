# P750 恰好 k 条边的最小代价游走

固定边数动态规划，即使负权或重复访问也有明确最小值。直接双击 index.html，全离线，无依赖。

## 范围及需求
公开精确长度最短路径（实际上允许重复的游走）问题。DP 初始化仅起点0代价，其余∞；每一层使用上一层进行全边松弛，不能从同层读或沿用更少步数。保留前驱可回溯长度恰好 k 的路径；没有负无穷，因为 k 有限。时间 O(k(n+m))，空间 O(kn)。独立 DFS 枚举小图全部长度 k 的游走。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://cses.fi/problemset/task/1724 —— 恰好 k 边的最短路径公开题
- https://www.cmi.ac.in/~prajakta/courses/f2016/sol3.pdf —— 精确边数DP与回溯教学
- https://cp-algorithms.com/graph/fixed_length_paths.html —— 精确长度与不超过长度的明确区别，另一种矩阵求解法

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：4点，0到3，4条边，含负环但边数固定

作者自验不能代替独立评审。
