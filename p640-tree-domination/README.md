# 树上最少支配点
Cornell CS482作业、Utrecht树DP讲义、UMich最小支配研究说明树上每点已选或相邻至少一个选中点的覆盖需求。1–14节点、根0、任意合法无环父编号。A选当前点，孩子可A/B/C；B不选且至少一个孩子A（其他孩子可A/B，必要时强制最小差额）；C不选且无选中孩子，等待父支配（全部孩子B）。每状态记录对应选择回溯，根只A/B，叶A1/B∞/C0。核心两遍线性时间；独立穷举全部节点子集，利用闭邻域并集核验。普通支配与P463每边覆盖、P624选点不相邻的目标不同。只抽象树，不承诺实际网络服务。
## 迭代
V0 写独立闭邻域全部子集枚举+实际见证断言，缺模型失败；V1 280种子树n1–14，单点/星/路径及成环边界；V2 可编辑树、支配见证图与三态回溯表；V3 实际离线1440/320，手算路径2、星1、单点、非法、14点初始化和清旧，截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://www.cs.cornell.edu/courses/cs482/2007su/Homework/hw08.htm — 树上最小权支配课程作业（本项单位权）。
- https://webspace.science.uu.nl/~neder003/2MMD30/lecturenotes/L7/L7.pdf — 三态区分与线性树DP。
- https://web.eecs.umich.edu/~qstout/abs/BR94dom.html — 最小支配研究与动态规划背景。
