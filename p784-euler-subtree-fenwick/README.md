# P784 子树动态区间和

DFS 进入顺序使子树连续，点赋值和子树求和由 Fenwick 完成。直接双击 index.html，全离线，无依赖。

## 范围及需求
固定根树 DFS 前序只在进入节点时记位置，退出记下一个空位，使子树 [tin,tout) 连续。Fenwick 使用1基内部槽，点赋值先计算新旧差再增加到树槽，查询前缀差。核心每次操作 O(log n)，本页面为核验独立扫描子树祖先关系，额外展示和校验不属于性能保证。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://www.cses.fi/problemset/task/1137 —— 公开树节点更新与子树和查询
- https://usaco.guide/gold/tree-euler?lang=py —— Euler 进入顺序线性化
- https://cp-algorithms.com/data_structures/fenwick.html —— Fenwick 点更新与前缀查询

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：先计算节点1子树2+4+5=11，更新后17，全树27，改根后24

作者自验不能代替独立评审。
