# 队首的代价
打开 index.html，种子0–2^32−1、初始操作数1–3000，集中/Mixed/重复值；生成序列后加排空指令，逐步检查累计比较、写入和真实出队。最小优先级先出，同优先级按入队ID先出；降序数组二分定位和手动搬移，尾端pop；堆数组交换堆化。一次比较指二元(优先级,id)比较，元素写入有效槽计1，交换计2，对末端删除不计写入，容量/内存分配和其它操作未计，不等同速度。
## 实验
20种子×3负载×2规模100/500=120记录，原始操作序列和完整出队、各比较写入保存 evidence/experiment.json。真实汇总见experiment-summary.txt；集中负载堆写149344 vs数组389254，混合堆写85760 vs数组41011，说明负载不同不能简单宣称堆更快。100独立负载逐出队用直接排序oracle核对。
## 参照
- Princeton Algorithms §2.4 https://algs4.cs.princeton.edu/24pq/ ：数组顺序与堆性质。
- Cornell CS2110 https://www.cs.cornell.edu/courses/cs2110/2025fa/lectures/lec18/ ：二分定位与线性搬移。
- MIT 6.006 Lecture8 https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/40d4851e550507ca14dc778b9b2266cc_MIT6_006S20_lec8.pdf ：优先队列及二叉堆。
## 迭代
V0手算、oracle与边界测试先写；V1真实结构计数与固定实验；V2步进图及出队明细；V3清除旧结果和实际双宽离线测试。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
