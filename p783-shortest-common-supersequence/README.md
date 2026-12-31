# P783 最短共同超序列

两串都作为子序列出现；动态规划长度表、确定性回溯与构造见证。直接双击 index.html，全离线，无依赖。

## 范围及需求
长度 DP d[i,j] 对两个后缀：相同字符合并一次，否则选择消费 A 或 B 的较短剩余方案。按实际DP重建最短串，状态边界为未消耗后缀长度。独立 LCS 一维DP验证 |SCS|=|A|+|B|−LCS，且直接扫描核验两个原串均为子序列。字符证据 HTML 转义，输出通过 textContent 显示。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/shortest-common-supersequence/?envId=wa2pb7hd&envType=problem-list-v2 —— 公开构造最短共同超序列需求
- https://www.cs.cmu.edu/~15451-s24/review/dp1.pdf —— CMU算法课 SCS 练习
- https://courses.washington.edu/tcss343/solutions/dynamicpractice2sol.pdf —— UW SCS 二维动态规划递推

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：abac / cab → cabac

作者自验不能代替独立评审。
