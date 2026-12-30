# 双堆中位数仪
需求：Stanford数据结构课与IIT的堆练习明确要求在线插入、快速查询中位数。本工具让学生逐个前缀查看双堆真实内容，尤其理解重复值和偶数长度平均。接收1–200整数、绝对值≤10亿；只添加，不删。中位数半整数可精确表示。低侧最大堆，高侧最小堆，插入后必要时移根；对照二分插入排序列表。算法插入O(log n)、读根O(1)，但此演示的完整快照及列表核查另计，不是测时结论。
## 迭代
V0 独立排序每前缀与堆不变量断言先写，缺模型真实失败；V1 实现双堆，100条流、3450个前缀；V2 增加步进、快照及逐步轨迹；V3 真实离线1440/320浏览器边界、无错误、修改清空结果。node test.cjs，node build.cjs，CHROME_BIN=实际Chrome python browser_test.py。
## 核实参照
- https://web.stanford.edu/class/archive/cs/cs166/cs166.1266/syllabus — 在线中位查询操作需求。
- https://moss.cs.iit.edu/cs331/notebooks/heaps.html — 双堆练习。
- https://cims.nyu.edu/~joannakl/aps_s21/slides/05-non-linear-ds_2.html — 中位数及堆的课程材料。
