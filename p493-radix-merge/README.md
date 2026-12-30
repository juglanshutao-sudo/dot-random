# 有符号字节排序

需求证据：MIT 6.006 比较模型排序下界及计数/基数排序，UT Austin 课程专门讨论稳定归并与计数的记录语义，Princeton COS226 解释 LSD 每轮稳定性的关键。本原创离线实验对真实有符号整数记录做逐轮双算法对比。

核实参考：
- [MIT 6.006 Lecture 7: Counting and Radix](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/resources/lecture-7-counting-sort-radix-sort-lower-bounds-for-sorting/)
- [Princeton COS226 LSD string sorts](https://www.cs.princeton.edu/courses/archive/spr14/cos226/lectures/51StringSorts-2x2.pdf)
- [UT Austin Analysis of Algorithms Lecture 10](https://www.cs.utexas.edu/~djimenez/utsa/cs3343/lecture10.html)

打开 index.html，输入0–2048个有符号32位整数。原顺序编号为0起。翻转符号位映射为有序无符号32位；逐字节从低到高稳定计数扫描，4轮，等键保持编号顺序。归并采用从小到大段宽、相同键取左。记录访问计数仅排序循环真实记录读写，不包含标签构造、输入复制、轨迹保存、独立验证；归并每次比较实际读取左右元素，复用已读取值，尾段访问计入。基数每轮两次读取及一次写入记录；256个前缀桶迭代，计数/分配游标增量另计。不可将这些不同单位简单合成运行时间或速度优势。

72样本（长度16/128/512×4种模式×6种子），均与显式 key/id 排序结果逐一核对。每种长度24组的实际合计：
|长度|LSD读|LSD写|桶前缀迭代|归并读|归并写|键比较|
|---:|---:|---:|---:|---:|---:|---:|
|16|3072|1536|24576|2470|1536|934|
|128|24576|12288|24576|35650|21504|14146|
|512|98304|49152|24576|185119|110592|74527|

原始完整输入、两实际输出记录、计数随 evidence/experiment.json.gz；node experiment.cjs 可重现原始 JSON，sha256sum 对照 evidence/experiment.sha256。此样本不涉及真实吞吐或时间。V0先写测试（缺模块红）；V1真实224组合与独立稳定性/计数、极值核验；V2单文件交互逐轮追踪；V3双宽真实离线浏览器。
