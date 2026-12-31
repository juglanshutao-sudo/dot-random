# P879 不同回文子序列计数

按值去重，不同的索引生成同一个回文仅计一次；BigInt精确值。直接双击 index.html，全离线，无依赖。

## 范围及需求
区间DP按不同端点容斥；相同端点根据内部最左/最右同字符区分重复的包装方式。精确BigInt不取模。O(n²)空间，内部搜索使最坏O(n³)简单实现。P655只求最长回文长度/见证；P767计算连续回文。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/count-different-palindromic-subsequences/ —— 公开去重回文子序列需求
- https://anh.cs.luc.edu/363/notes/09dynProg.html —— 区间子序列动态规划课
- https://ksvi.mff.cuni.cz/~dingle/2023-4/prog_2/notes_9.html —— 区间动态规划应用

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：bccb => b,c,bb,cc,bcb,bccb

作者自验不能代替独立评审。
