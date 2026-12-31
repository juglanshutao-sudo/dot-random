# P862 最长上升子序列计数

严格上升，按索引区分同值序列；BigInt 精确计数及见证。直接双击 index.html，全离线，无依赖。

## 范围及需求
不同于P271 LIS长度和P846最大和，这里计数并保留精确整数。按右端索引划分互不重复，严格比较 <，同长度累加，最大长度各尾点再求和。O(n²)时间、O(n)状态，见证取最先更新的前驱。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/number-of-longest-increasing-subsequence/ —— 公开严格LIS计数题
- https://cp-algorithms.com/dynamic_programming/longest_increasing_subsequence.html —— DP及计数扩展
- https://www.cs.toronto.edu/~vassos/c73-notes/Notes.pdf —— 子序列动态规划教材

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：1 3 5 4 7 => 长4，方案2

作者自验不能代替独立评审。
