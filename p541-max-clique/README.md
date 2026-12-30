# 团簇搜索台
最大团在组合搜索和图算法研究中是基本困难问题（京都大学报告介绍精确搜索、上界及应用）。本工具适合复核小型图而非求解大型实际网络。1–14个编号节点，无向无环、非重复边；种子生成只为可复现教学。分支选择后只保留相邻候选，候选数量给出安全上界。与独立逐子集逐对检查对照，输出任意最大团，不宣称枚举全部最优。
## 实验
72个样本（n=8,11,14；密度15/50/85%；种子1–8），全部最优大小相同。14节点时，8个样本分支调用合计143、336、822，对应每组穷举131072子集。计量单位不同，不是时间比，更不是普遍速度结论。原始图矩阵及计数见 evidence/experiment.json，node experiment.cjs 重跑。
## 迭代
V0 先写断言，缺模型失败日志；V1 实现分支与独立穷举，280组含空/完全图，检查见证；V2 种子、图谱及搜索计数的独立HTML；V3 离线Chromium两尺寸操作、边界、错误、修改清结果与截图。node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。
## 核实参照
- https://www.bic.kyoto-u.ac.jp/egis/abstract/20.02.07.html 京都大学报告：问题与精确上界需求。
- https://www.jstage.jst.go.jp/article/ipsjjip/25/0/25_667/_article/-char/en Tomita等，精确搜索改进及实验。
- https://globals.ieice.org/en_transactions/information/10.1587/transinf.E96.D.1286/_p Tomita等，分支定界和更强上界。本文仅实现基础候选数上界，非复刻论文高级算法。
