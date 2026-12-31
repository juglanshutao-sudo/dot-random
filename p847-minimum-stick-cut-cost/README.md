# P847 最小切木棒代价

每次切割费用是当时所在木段长度，区间DP恢复真实执行顺序。直接双击 index.html，全离线，无依赖。

## 范围及需求
以排序切点（含0,L）作为区间边界；若区间无内部切点费用0，否则枚举第一次切割 k，费用为整段长加左右子问题。按先序重建每次切点，并独立模拟当前分段账本求成本。排序并非执行顺序。复杂度 O(k³)，与真实切削机械工艺无关，不涉及刀具/材料或时间。短输入独立枚举所有实际切割顺序验证最优。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/minimum-cost-to-cut-a-stick/ —— 公开最小切棒费用与DP
- https://onlinejudge.org/external/100/10003.pdf —— UVa Cutting Sticks 真实题源
- https://i.cs.hku.hk/~provinci/files/b2-programming_challenges.pdf —— 港大课程资料中的不同切序成本

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：长度10，切2/4/7，最优20

作者自验不能代替独立评审。
