# 闭环巡访实验
TSP是闭环路由和加工路径的数学抽象。Berkeley CS267课程作业明确要求闭环精确路径；Duke和GWU讲义给出Held–Karp子集最优原理。此处3–10个互异整数坐标，绝对值≤10000，完整二维欧氏图，固定0起点，恰访一次并返回。DP[S,u]向未访问v更新、保存前驱，到全访问再加返程。最近邻选距离最小未访问点，同分最小编号。独立暴力枚举( n−1 )!条闭环（镜像方向分别计数）。比较精确最优而非宣称最快真实耗时。算法最优对应浮点欧氏计算，显示四位小数，近似误差有限；无道路、障碍、权重或现实车辆约束。
## 实验
72合成实例 n6/8/10、均匀/双簇/扰动环、种子1–8。全部与独立闭环全排列核验一致；实际近邻相对差及计数见 evidence/experiment-summary.txt 和原始 experiment.json。不同计数单位不用于宣传速度。样本差距不代表一般分布或性能保证。
## V0–V3
V0 独立全排列+见证断言，缺模型真实失败；V1 96种子点集n3–10、矩形与重复拒绝，DP精确/见证核验；V2 坐标生成与同轴两路线图、真实计数；V3 真实离线1440/320，矩形手算、无效、n10全排列数、修改清旧、截图。node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://courses.cs.duke.edu/fall12/compsci330/restricted/lectures/LectureDynamicProgramming.pdf — 子集DP递推。
- https://www2.seas.gwu.edu/~simhaweb/champalg/tsp/tsp.html — 精确与启发式基线。
- https://people.eecs.berkeley.edu/~demmel/cs267/assignment4.html — 课程的闭环最优化与全枚举需求。
