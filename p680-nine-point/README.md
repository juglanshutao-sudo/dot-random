# P680 九点共圆
需求：几何学习者快速观察锐、钝、直、等边及退化三角形的欧拉线与九点圆，不依赖几何软件。输入 A/B/C 坐标（−20 到20）自动适配视图，三类点区分，输出残差。近共线（两倍叉积绝对值小于最长边平方乘1e-8）拒绝不稳定构造；等边中心重合方向不唯一；直角点可重合，钝角垂足允许边的延长线；红线仅画 O−H 段。
- https://mathworld.wolfram.com/Nine-PointCircle.html — 三组九点及圆。
- https://mathworld.wolfram.com/EulerLine.html — 中心共线关系。
- https://mathworld.wolfram.com/Orthocenter.html — 垂心及直角特例。
- https://maa.org/wp-content/uploads/2025/02/mf2009-studentbook.pdf#page=31 — 几何教学研究背景。
V0 核心缺失红测；V1/V2 采用一般向量公式实现，对 A=(0,0)、B=(a,0)、C=(x,y) 独立解析外心(a/2,(x²+y²−ax)/(2y))和垂心(x,x(a−x)/y)，880 非退化案例最大九点径向差3.56e-15，88共线及重复点拒绝。V3 实测 1440/320，五预设、非法输入清除旧结果、恢复。复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。数值有限精度，不是形式证明。
