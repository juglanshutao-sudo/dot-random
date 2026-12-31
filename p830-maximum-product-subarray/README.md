# P830 最大乘积子数组

同时维护以每点结尾的最大和最小乘积，恢复最大乘积连续区间。直接双击 index.html，全离线，无依赖。

## 范围及需求
每次从三候选：单个当前值、前一步最大终止乘积×当前、前一步最小终止乘积×当前。符号翻转使最小值必要；保存两个起点并在全局最大改善时记录真实闭区间。核心一次扫描，但 BigInt 位数影响乘法成本；不把它当固定字长常数时间。逐区间独立枚举实际乘积核验。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/maximum-product-subarray/?envId=v3sayo8s&envType=problem-list-v2 —— 最大乘积子数组公开题与负数/零需求
- https://github.com/LeetCode-Feedback/LeetCode-Feedback/issues/38413 —— 真实负零边界反馈
- https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/487dc976eabd0f9bcd6a3c385203ea27_MIT6_006S20_r16.pdf —— 非空连续区间动态规划方法（和问题作为参照）

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：[-2,3,-4] 给出最大乘积24

作者自验不能代替独立评审。
