# 分拆序号簿

需求证据：NIST DLMF 定义及计算无限制分拆函数；Skiena 课程讲解分拆的排名与反排名；2025 原始研究将排名/反排名用于并行划分生成任务。原创工具定义清晰的字典序与 BigInt 位置定位，不生成全部大n分拆。

核实参考：
- [NIST DLMF 27.14 Unrestricted Partitions](https://dlmf.nist.gov/27.14)
- [Skiena Ranking and Unranking Integer Partitions](https://www3.cs.stonybrook.edu/~skiena/392/brazil/lecture3.pdf)
- [Strategies for Parallelization of Algorithms for Integer Partition](https://www.mdpi.com/1999-4893/18/10/655)

打开 index.html，n=0–500。每个分拆是正整数非增序列且总和n；按从左到右首次不同项，较小者在前；从1编号。同总和的合法分拆不会是真前缀关系。n=0仅空分拆。二维表 F(s,m) 为总和s、各项≤m的分拆数；F(0,m)=1、F(s,0)=0(s>0)，F(s,m)=F(s,m−1)+F(s−m,m)若 s≥m。排名逐项累加较小首项块 F(s−k,k)，反排名逐块扣减直到定位，最后返回互逆核验。所有计数与序号为 BigInt；n500 超过安全整数。相同n每次查询重建表，规模受限为500。

V0先写测试红；V1真实n0–18全量独立枚举多重性组合并排序，逐项核查 rank/unrank；独立 Euler 五边形递推核对 p(500)，大数首/中/末互逆；V2单网页计数/双向定位与过期清除；V3双宽真实离线浏览器。
