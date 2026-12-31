# P816 树距离平方矩换根

从所有根计算距离平方和，换根时保留一阶矩与子树条件量。直接双击 index.html，全离线，无依赖。

## 范围及需求
二阶距离平方和是距离矩、hyper-Wiener类指标基础。对初始根后序递推子树规模、距离一阶与二阶矩，子树移到父节点时 (d+1)²=d²+2d+1；沿父 u 换到子 v 时，子树旧距离少1、其余多1，展开得到 Q[v]=Q[u]+n+2S[u]−4(down1[v]+size[v])。同时更新 S。核心 O(n)，独立每根 BFS 得到全部距离后平方，验证两阶以及换根差。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://www.sciencedirect.com/science/article/pii/S0096300318307409 —— 平方距离用于 hyper-Wiener 指标的研究需求
- https://cses.fi/problemset/task/1133/ —— 相关一阶全根距离和题源
- https://usaco.guide/problems/cses-1133-tree-distances-ii/solution —— 一阶换根法基础，本文扩展二阶

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：7节点一般树

作者自验不能代替独立评审。
