# P736 树边路径计数

批量树路径只标记端点与最近共同祖先，再从叶到根汇总边负载。直接双击 index.html，全离线，无依赖。

## 范围及需求
公开题型统计每条树边被多少次路径经过，区别于旧版 LCA 查找和节点路径数。每条查询 diff[a]++、diff[b]++、diff[LCA]−=2。逆序遍历（因为父编号较小）汇总子树值即对应父边经过次数。二进制提升与预处理 O((n+q)log n)，对照逐查询显式遍历路径。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://codeforces.com/problemset/problem/191/C —— 公开树边经过次数需求
- https://cp-algorithms.com/graph/lca_binary_lifting.html —— 最近共同祖先二进制提升
- https://cses.fi/problemset/task/1136/ —— 相关节点路径计数问题，注意边和点的差分公式不同

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：完整深度2树、4条跨叶路径与1条空路径

作者自验不能代替独立评审。
