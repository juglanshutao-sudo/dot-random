# 配对成本棋盘
输入虚构平方成本矩阵，模型1–12阶、UI≤8阶，整数±10000；Hungarian原始-对偶算法、最短增广式维护势u/v、当前部分匹配和实际事件。允许负成本/相等，找一个最优完美匹配（不保证唯一），每行每列1项。暂态未处理行可能违反对偶不等式；终态证书检查全约束、紧匹配与目标相等。非现实人事工具。
## 验证
手算3阶最小5，负成本−7，零矩阵；120随机种子n≤6独立枚举所有排列 oracle、每步最终完整匹配/对偶可行/紧边/目标一致性，非法矩阵。3组Node、真实1440/320浏览器。
## 参照/需求
- UCSD Integer Programming https://econweb.ucsd.edu/~v2crawford/SuppHandoutIntegerProgramming.pdf ：assignment primal/dual。
- Emory Hungarian method https://www.cs.emory.edu/~cheung/Courses/253/Syllabus/Assignment/algorithm.html ：增广匹配和成本调整。
- Monash公开练习 https://www.monash.edu/student-academic-success/mathematics/graphs-and-networks/matching ：最小分配模型教学需求。
## 迭代
V0先写测试失败；V1真实算法及排列/对偶验证；V2成本与约化成本过程；V3失效、实际双宽浏览器。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
