# P815 最长交替子序列

相邻差严格正负交替，动态规划构造原数组中的索引证据。直接双击 index.html，全离线，无依赖。

## 范围及需求
每个终点 i 有两状态：最后一步严格上升或下降，遍历此前 j、若差符号满足则从反向状态延长1。平值不转移，记录实际前驱以回溯索引，选取确定性最先遇到的同长度方案。核心 O(n²)，独立枚举全部子序列掩码验证小数组，见证逐项检查原下标顺序和差值符号。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/wiggle-subsequence/description/?trk=public_post_comment-text —— 公开最长严格摆动子序列题
- https://math.mit.edu/~rstan/papers/altseq.pdf —— Stanley 交替子序列研究（排列特例）
- https://dmtcs.episciences.org/2956 —— 最长交替子序列与局部极值研究

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：1,7,4,9,2,5,5,3,8，中间重复值不选两次

作者自验不能代替独立评审。
