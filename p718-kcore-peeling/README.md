# P718 图的 k 核剥离

可视化每个顶点的核数、剥离顺序，以及指定 k 核。直接双击 index.html，全离线，无依赖。

## 范围及需求
社交网络结构分析与图算法练习。实现使用扫描找最小修正度数的 O(n²+m) 教学版本；只在邻点修正度数大于当前核数时减一，不冒称论文的线性桶排序。独立真值枚举全部诱导子图，核数是包含顶点的最大最小度。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://arxiv.org/abs/cs/0310049 —— 原始核分解算法研究
- https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.core.core_number.html —— 核数规范
- https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.core.k_core.html —— 核子图接口

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：K4 与三角形经桥连接，另有叶子

作者自验不能代替独立评审。
