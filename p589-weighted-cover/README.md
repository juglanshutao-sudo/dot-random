# 加权覆盖实验
CMU高级算法作业、Cornell加权覆盖近似讲义及Washington University图算法资料讨论最小成本集合覆盖。可抽象资源协调，但仅小型符号集合实验。1–10元素、1–14非空候选、正整数成本1–1000。贪心最小成本/新增元素数（交叉乘法避免浮点同分误差，先下标）；精确逐候选子集枚举，独立按元素覆盖掩码DP核验。允许重叠，与exact cover区分；若并集不覆盖全体则不可行。无实际采购或资源部署。
## 探索
72种子样本 n6/8/10、12候选、密度15/50/85%、种子1–8（生成器注入元素确保可行），全部精确最优与独立DP一致。严格差距分别13、6、5/24；最大比率1.274510、1.375000、1.666667。另含明确反例：六元素，S0覆盖0,1,3,4；S1覆盖0,1,2；S2覆盖3,4,5；均成本4。贪心12、最优8。真实操作数（各自单位不同）和原始数据见 evidence/experiment-summary.txt 和 experiment.json。限定样本不宣称普遍比率或耗时。
## V0–V3
V0 先写独立覆盖状态DP与见证断言，缺实现失败；V1 270种子+反例/不可行/无效边界；V2 集合矩阵、成本差及覆盖轨迹；V3 实际离线Chromium1440/320、反例、无解、14候选极限、非法输入和清除旧状态。node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=实际Chrome python browser_test.py。
## 核实参照
- https://www.cs.cornell.edu/courses/cs6820/2012fa/handouts/approx_algs.pdf — 加权新覆盖成本贪心。
- https://www.cs.cmu.edu/~15850/hws/h4.pdf — 最小加权覆盖的课程作业。
- https://www.arl.wustl.edu/~jon.turner/gads/approxAlgorithms/setCover/setCover.html — 加权覆盖模型与贪心求解。
