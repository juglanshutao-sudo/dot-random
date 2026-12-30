# 距离桶与堆
1–64点合成有向图、非负整数权0..64，源可选。Dial分配(n−1)×实际最大权+1绝对距离桶（有限简单最短路上界），单调扫描，桶内LIFO；堆同距离按小节点ID。懒更新：每次改进新入队、旧条目出队标过期。真实入出队、边检查、改进、过期、堆比较与桶前进分别计数，不同工作类型及空间成本不能当墙钟时间。
## 实验
12种子×2规模16/32×2密度×2权范围2/32=96图；原始边集、全距离（JSON Infinity保存null）、确定顺序及实际操作统计 evidence/experiment.json。各24组，稀疏权2堆比较3584/桶前进107、权32=3305/1884；稠密权2=7909/49、权32=10724/836。120额外图独立Bellman-Ford oracle，包括全零权、不可达、懒更新。所有距离一致。
## 参照/需求
- Northwestern公开作业 https://www.eecs.northwestern.edu/~dda902/336/hw5-sol.pdf ：Dial有界整数桶直接教学任务。
- CMU Dijkstra https://www.cs.cmu.edu/~15210-f26/notes/17-dijkstra.pdf ：优先队列确定距离。
- Virginia Tech OpenDSA https://opendsa.cs.vt.edu/ODSA/Books/duke/cs201/spring-2025/MW/html/GraphShortest.html ：懒条目与优先队列。
## 迭代
V0先写测试失败；V1真实两队列及96组数据；V2统计、全距离和边表；V3失效/边界及1440/320真实浏览器。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
