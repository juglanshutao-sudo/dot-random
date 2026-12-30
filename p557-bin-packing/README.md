# 箱容对照实验
一维装箱是装载/切割/排程的抽象约束，Garey等原论文及UCI实作课程均讨论算法与实际解质量。输入1–12个正整数物品，容量1–1000；尺寸不得超过箱容。FF 保留到达顺序，FFD 获知全序列后降序处理。精确搜索依次放置降序物品、相同当前载荷的箱子只探索一个；已有箱数≥ incumbent 或达到总量下界时截止。子集分区的完全枚举动态规划作独立最优核验：每个箱含待分配物品中最小编号，用所有可行子集覆盖并递归其补集。输出一个见证，不枚举全最优。只讨论一维容积，不是实际运输方案。
## 实验
72合成样本（n6、9、12；三种分布；种子1–8，容量20），另加2反例。原始数据及真实计数 evidence/experiment.json；摘要 experiment-summary.txt。反例[4,4,6,6]容量10，FF=3、FFD=最优2；[6,5,3,2,2,2]容量10，FFD=3、最优2。真实箱检查、搜索节点、子掩码计数属于不同单位，不宣传速度比；比率和差距仅对给定样本。
## 迭代
V0 独立覆盖断言先写，缺实现真实失败；V1 432合成数组及反例，全部与独立子集分区一致并校验见证；V2 可编辑容量/尺寸、生成器、分箱图及计数；V3 真实离线Chromium1440/320，反例、无效、边界、修改清空、截图。node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://mathweb.ucsd.edu/~ronspubs/73_08_packing.pdf — 原始装箱启发式与用途研究。
- https://ics.uci.edu/~goodrich/teach/cs165/proj/proj2.html — 比较装箱解质量实验课程。
- https://www2.seas.gwu.edu/~simhaweb/cs151/lectures/module11/module11.html — FF、FFD定义与课堂练习。
