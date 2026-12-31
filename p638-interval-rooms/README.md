# 最少活动室
Princeton Kleinberg–Tardos贪心讲义、UT Austin经典算法和CSU Stanislaus课程练习均讨论教室最少分配。输入0–40行半开区间[s,e)，整数0≤s≤e≤100；空区间不占任何资源，接触端点可复用。按开始时间排序，最小堆存每间房最后结束时刻，最早结束不晚于新开始即复用，否则增加房间。独立端点扫描在同刻先结束再开始，峰值同时占用作为资源下界和具体时刻/活动证书。堆贪心达到下界。O(n log n)，不解决现实地点、换场、缓冲和偏好，区别刺穿闭区间与选择子集。
## 迭代
V0 先写直接逐整数时刻计算最大重叠及实际房间两两合法性、空长度断言，缺模型失败；V1 820种子区间集合与半开、零长度反例；V2 资源时间轴与重叠证书/分配表；V3 实际离线1440/320，端点复用、零长度、空输入、40全重叠上界、非法与清旧结果，截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsI-2x2.pdf — 讲座起点贪心和最大重叠下界。
- https://users.ece.utexas.edu/~garg/publicCompanion/chapter6-classical.html — 房间优先队列及最少资源。
- https://www.cs.csustan.edu/~john/Classes/Previous_Semesters/CS4440_TheoryOfAlgorithms/2020_02_Spr/Exercises/solution03Intervals.html — 实际课程练习。
