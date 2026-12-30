# 近邻观测站
打开 index.html；生成合成均匀、双簇或共线点，点地图或输入整数0–100查询。KD树按XY交替中位数平衡划分；优先查询侧后以平面距离平方剪枝，等于当前最优时仍搜对侧保障最小ID平局。允许坐标重叠，ID唯一。线性基线枚举所有点；只统计距离计算次数，建树、排序成本/时间未计；二维合成数据非通用性能证明。
## 真实实验
24种子×3分布×2规模64/256，每图5个查询，共720。原始点、查询、KD访问ID/精确距离/线性结果见 evidence/experiment.json；uniform/cluster/line各240查询，KD距离计算2912/5945/8246，线性各38400。600组额外查询与独立排序oracle校验，包括平局/重合。
## 参照/需求
- Princeton COS226公开Kd-Trees作业 https://www.cs.princeton.edu/courses/archive/spring26/cos226/assignments/kdtree/specification.php ：要求实现KD最近邻及性能比较。
- CMU KD Tree讲义 https://www.cs.cmu.edu/~ckingsf/bioinfo-lectures/kdtrees.pdf ：距离下界剪枝。
- Stanford CS106L assignment https://web.stanford.edu/class/archive/cs/cs106l/cs106l.1162/handouts/assignment-3-kdtree.pdf ：最近邻教学、branch-and-bound。
## 迭代
V0测试先写、未实现失败；V1中位树和独立排序oracle、固定实验；V2地图与访问点颜色；V3真实点击、失效状态、双视口。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
