# 柱状图最大矩形
Purdue竞赛编程课列为经典单调栈应用、Princeton几何算法材料及LeetCode题源均有柱高最大矩形任务。数学模型0–80根宽1整数柱、高0–100万；空或全零面积0、无正面积见证。单调严格递增栈项保存高度与可向左延伸的最早位置。遇较低柱，弹出较高项，计算高度乘连续宽度；等高合并保留最早左端。最终补0清栈。正面积平局选较小左端再较小右端。基础算法线性时间，日志保存栈快照额外开销另计，非时间测量。
## 迭代
V0 独立枚举所有连续区间及最小高度，缺模型失败；V1 1220种子柱序列含n0–60，每个最大面积、确定性同分见证与独立枚举一致；V2 可改数据、比例图框和栈轨迹；V3 真实离线1440/320，典型、零、平局、80柱极值、无效、修改清旧、截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://www.cs.purdue.edu/homes/luo401/teaching/cs311-fall2023/index.html — 单调栈及柱状图任务。
- https://algs4.cs.princeton.edu/91primitives/ — 几何柱状图矩形。
- https://leetcode.com/problems/largest-rectangle-in-histogram/ — 正式题源及单位宽度。
