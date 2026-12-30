# 流式榜单
输入种子, N=1..10000, k=0..10000（k>N返回全部，k=0空）；固定原始流，排名值降序+同值早ID优先，堆根最差候选，依序消费、只保留至多k候选；最终候选也用与完整排序相同的归并排序，最终比较单列。候选保留个数不是实际JS内存：输入数组仍在演示中、完整排序工作副本未计。比较一次为复合排名比较，非墙钟速度。
## 实验
20种子×3分布×3k=180组，N=500；原始序列、完整两个结果ID/值和真实比较记录 evidence/experiment.json。均匀k5堆11742 vs77187；k500堆95238 vs77187；近升序k50堆99410 vs47593，明确反例。100额外固定流×4k独立JS排序oracle校验稳定排名，空k与k>N。
## 参照/需求
- Stanford CS106B公开Streaming Top-k作业 https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1272/assignments/5-pqueue-pqclient/ ：直接实现需求。
- Oregon State https://web.engr.oregonstate.edu/~huanlian/algorithms_course/1-datastructures/heap_apps.html ：有界堆原理。
- Princeton Algorithms https://algs4.cs.princeton.edu/24pq/ ：二叉堆操作。
## 迭代
V0先写测试失败；V1真实算法及180实验；V2实际比较和Top-k表；V3边界/失效、离线双宽实际操作。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
