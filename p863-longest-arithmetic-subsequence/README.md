# P863 最长等差子序列重建

不限公差，保留输入顺序，从差值状态追溯一条最长见证。直接双击 index.html，全离线，无依赖。

## 范围及需求
与连续等差区间不同：可跳过元素，但不能改变顺序。DP为每个尾点和差值记最佳链，转移 O(n²)；最多 O(n²) 状态。首次获等长的前驱不覆盖。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/longest-arithmetic-subsequence/ —— 公开最长等差子序列任务
- https://leetcode.com/problems/arithmetic-slices-ii-subsequence/ —— 等差索引子序列与公差状态
- https://www.cs.toronto.edu/~vassos/c73-notes/Notes.pdf —— 子序列DP的最优子结构

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：20 1 15 3 10 5 8 => 20 15 10 5

作者自验不能代替独立评审。
