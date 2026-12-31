# P751 双不相交子数组最大和

每段至少 L 个元素：前缀和计算左右最优，再枚举分界。直接双击 index.html，全离线，无依赖。

## 范围及需求
最小长度而非精确长度。使用前缀和与 r−L 以前最小前缀求每个前缀内合法最大区间；对逆序数组执行相同计算得到后缀最优。遍历所有允许分界相加即选取两段的全局最优，不存在空段；并列答案任选一组。核心 O(n)，记录每分界的两个合法见证；独立枚举四端点用于校验。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/sum-of-k-subarrays-with-length-at-least-m/?slug=longest-palindrom —— 原型公开题，本文限制恰好2段
- https://leetcode.com/problems/maximum-sum-of-two-non-overlapping-subarrays/ —— 相关双区间不重叠约束（原题为精确长度）
- https://usaco.guide/silver/more-prefix-sums —— 前缀和与前缀最小值技术

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：最小长度2，左右高和区域被大负数隔开

作者自验不能代替独立评审。
