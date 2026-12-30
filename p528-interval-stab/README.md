# 闭区间穿点

需求证据：Nielsen 的区间/盒刺穿研究给出一维最优区间算法；UMD CMSC451 作业明确讨论最小刺点可移到右端点；Erickson 贪心教材章节提出最少点刺穿区间任务。本原创工具提供完整刺点覆盖和同数互不相交证书，不只是数目。

核实参考：
- [Nielsen, Stabbing boxes, TCS 一维区间算法](https://www.lix.polytechnique.fr/~nielsen/PiercingBoxes/2000-J-TCS-StabbingBoxes.pdf)
- [University of Maryland CMSC451 HW2](https://www.cs.umd.edu/class/fall2017/cmsc451-0101/Handouts/hw2.pdf)
- [Jeff Erickson Algorithms, Greedy Algorithms exercises](https://isaac.lsu.edu/class_2025_spring/local/Algorithms-JeffE.pdf)

打开 index.html，0–16闭区间，整数端点−1000至1000，l≤r。按右端升序（平局左端、原编号），如果上一选择点 p≥当前l，则 p≤当前r 也成立，复用；否则新增当前r。新选的每个证书区间与上一个严格不相交，因为下一左端大于上一右端。任意覆盖解须各用至少一个点，故当前解的点数达到下界。逐一检查实际覆盖；重复和零长度区间允许；端点相接可共享一点。仅一维无权闭区间。

V0先行测试红；V1实际286随机小区间集合，独立枚举[-5,5]内全部整数点子集求最优，另端点共享、空集、重复、16区间边界；V2单HTML闭区间图与证书；V3真实双宽离线浏览器。
