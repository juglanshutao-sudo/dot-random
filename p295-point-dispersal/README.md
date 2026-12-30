# 散点密度实验
单位正方形固定随机候选序列，均匀法接受前N，硬核法（朴素全点逐次拒绝的Poisson disk约束，不是Bridson实现）拒绝最小距离<r。N=20/40/80，r=α/√N，α=.35/.55/.8，4对种子，36样本。每配置限10000候选，失败记录实际点数且不纳入成对统计。真实指标：全部点对最小距离/最近邻均值，21×21规则探针最大/平均最近点距离；实际候选拒绝和提前退出前距离检查次数。网格最大仅真实覆盖半径下界。没有耗时、视觉偏好或总体概率推论。可证伪假设：最小距离全部改善、网格最大距离全部改善。raw JSON逐点及CSV，node generate_data.cjs复现。
- [Bridson SIGGRAPH 原始论文](https://www.cs.ubc.ca/~rbridson/docs/bridson-siggraph07-poissondisk.pdf#page=1)
- [SciPy公开 API 需求及半径约束](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.qmc.PoissonDisk.html)
- [Wolfram公开对照演示](https://demonstrations.wolfram.com/PoissonDiskSampling/)
V0红；V1随机流/拒绝及统计；V2双图和CSV；V3双宽全36选择与逐字节CSV，Node暴力距离和失败测试。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
