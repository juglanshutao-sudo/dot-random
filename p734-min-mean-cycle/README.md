# P734 最小平均环

Karp 动态规划与小图简单环穷举，寻找单位边最小平均权重。直接双击 index.html，全离线，无依赖。

## 范围及需求
图上长期平均边成本的数学问题。先以可达性闭包分出 SCC（教学规模 O(n³)），分别从分量首顶点作精确步数最短权重 DP；通过 min_v max_k (F_m(v)−F_k(v))/(m−k) 求分量均值，跳过不可达项。无出边单点不算环，有自环单点算环。简单环 DFS 从最小编号开始去除旋转重复，用作独立值和路径证据，绝不伪称证据来自 Karp 反向恢复。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://www2.eecs.berkeley.edu/Pubs/TechRpts/1977/29121.html —— Karp 1977 原始报告
- https://www.sciencedirect.com/science/article/pii/0012365X78900110 —— 发表于离散数学的最小环均值定义
- https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.cycles.simple_cycles.html —— 独立简单环枚举语义

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：两个有环分量，平均权重 -2/3 与 -2

作者自验不能代替独立评审。
