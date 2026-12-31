# P719 滑窗逆序计数

固定长度窗口，比较 Fenwick 增量维护与逐窗双循环。直接双击 index.html，全离线，无依赖。

## 范围及需求
固定长子数组逆序最小值的公开题目需求。与静态逆序不同，每步先减去退出最左元素与其余较小值的配对，再加进入最右元素与其余较大值的配对。Fenwick 查询前缀频数处理重复值；树访问指标只计模型的查询/更新节点，不能代表运行延迟。压缩排序 O(n log n)，滑窗 O(n log m)，验证 O(nk²)。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/minimum-inversion-count-in-subarrays-of-fixed-length/ —— 公开固定窗口逆序需求
- https://cp-algorithms.com/data_structures/fenwick.html —— Fenwick 前缀频数
- https://atcoder.jp/contests/awc0112/editorial/22101 —— 公开 Fenwick 静态逆序计算参照（仅作技术参照，非窗口题）

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：7 3 5 1 1 9 2 6 0 8 4，k=4

作者自验不能代替独立评审。
