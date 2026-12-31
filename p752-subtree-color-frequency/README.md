# P752 子树颜色频数小并大

每个子树合并颜色计数表，记录不同色数量、最高频颜色与合并开销。直接双击 index.html，全离线，无依赖。

## 范围及需求
以子树节点总数为质量，将较小质量的颜色频数 Map 合并到较大质量的 Map。质量对重复颜色也可加，因此每个小侧的原始节点搬迁次数至多 log n；条目访问数不超过合并的小侧节点质量。复用容器后必须保存独立快照以防父节点后来修改已展示的子树统计。完整子树快照的展示开销可能为 O(n²)，不宣称全程序 O(n log n)。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://cses.fi/problemset/task/1139/ —— 公开子树不同颜色数量需求
- https://codeforces.com/problemset/problem/600/E?locale=en —— 每个子树并列最高频颜色的公开需求
- https://usaco.guide/plat/merging —— 小并大数据结构算法

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：8个节点，颜色2出现3次

作者自验不能代替独立评审。
