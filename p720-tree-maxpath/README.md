# P720 二叉树最大权路径

任意非空简单路径，不要求穿过根；展示最优路径证据。直接双击 index.html，全离线，无依赖。

## 范围及需求
公开二叉树最大路径和题目；边无权，路径是节点权重之和且不可重复，必须至少一个节点。树形 DP 保留最高单支及经当前点左右两支正增益；以负无穷启动最大值，避免全负数被空路径覆盖。并列路径任取一条。独立校验从所有起点遍历到每个可能终点，重算路径证据。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/binary-tree-maximum-path-sum/ —— 最大非空权路径问题及实例
- https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.simple_paths.all_simple_paths.html —— 简单路径枚举
- https://networkx.org/documentation/stable/reference/algorithms/tree.html —— 树的无环连接定义

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：-10 9 20 15 7 / 0 0 2 2

作者自验不能代替独立评审。
