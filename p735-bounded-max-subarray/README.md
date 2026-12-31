# P735 受限长度最大子数组

在长度下限和上限间寻找最大区间和，查看前缀最小值队列。直接双击 index.html，全离线，无依赖。

## 范围及需求
使用范围约束的滑动前缀最小值。算法队列只做尾部弹出、尾部追加与头索引前进，每个候选入出一次；核心 O(n)，但演示保存每步队列快照可增加至 O(n²)。独立暴力枚举合法区间，结果可验证。并列最优区间取算法首先遇到的一条。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://cses.fi/problemset/task/1644/ —— 固定长度范围最大子数组的公开要求
- https://cp-algorithms.com/data_structures/stack_queue_modification.html —— 索引版单调最小队列
- https://usaco.guide/silver/more-prefix-sums —— 前缀和减最小前缀的教学参照

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：CSES 示例，长度 2–4

作者自验不能代替独立评审。
