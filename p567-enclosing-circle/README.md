# P567 最小包围圆实验 v0.1.0
需求：几何碰撞粗检、点云包围体常需最紧圆；可对比随机顺序增量算法和边界候选穷举的数值一致性、实际包含检查次数，不把操作计数冒充耗时。
参考（检索核实）：
- https://www.ibr.cs.tu-bs.de/courses/ws2122/ag/otherstuff/smallest-disk-welzl.pdf — Welzl 原文
- https://doc.cgal.org/latest/Bounding_volumes/classCGAL_1_1Min__circle__2.html — 支撑集至多3个
- https://cs.uwaterloo.ca/~alubiw/CS763/CS763-Lecture7-final.pdf — 随机增量介绍
点集整数，1/2/8/16/24点，随机/共线/重复/簇及离群，点集和顺序种子分开。递归随机增量：Fisher-Yates后递归移除最后一点，若不在返回圆内则加入边界集；边界至多3点用小规模枚举。全体穷举候选单点零圆、两点直径、非共线三点外接圆。包含检查计每次调用（空圆亦计），候选计每个已构造非空圆被提交检测（不保证全点检测），递归计调用。平方距离容差1e−9，有限整数域不保证任意数值尺度。
V0 Node 缺模块失败；V1 退化点/重合共线/直角钝角；V2 180个组合、40不同点集，独立 Python Fraction 精确穷举1/2/3点，最大坐标/半径差3.55e−15。包含检查累计增量16796、穷举85116，然而180例中增量103例更多，77例更少；小/重复/共线点集与短路影响结果。原始数据见 evidence/raw.json。
V3 实际离线 Chromium 双宽度各20配置、陈旧清除、非法输入拒绝、修改顺序、无溢出。复现 node test.cjs; node generate.cjs > evidence/raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
