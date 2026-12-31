# 有限计数器
MIT算法百科（Cormode）、IIT Hyderabad概率计算讲义及Texas流算法课程介绍频繁元素有限内存问题；真实需求是高频候选发现而非已知全频排序。输入1–300个0–99整数标签，k1–12计数槽。一遍遇已存标签递增，新标签若槽未满则插入，否则全部槽递减并忽略当前标签。D轮抵消删除(k+1)D项，因此真频−估计介于0与D，严格超过n/(k+1)一定保留；等于阈值可被遗漏。第二遍仅数候选并筛严格阈值。演示的全频表单独构建用于核验，不能算进一遍有限槽算法空间，也不保证低频标签完整。
## 探索
162合成流：n60/150/300、k2/5/10、种子1–6、均匀/偏斜/循环。原始 evidence/experiment.json（或.gz，元数据见SHA）及 experiment-summary.txt；对照遗漏数、最大低估、严格高频召回与真实减一计数。循环是固定对照而与种子无关。仅报告有限样本结果，不宣传速度或实际分布。显式边界周期[0,1,2,0,1,2]且k=2，三个真频数都等于阈值2，槽可全空。
## V0–V3
V0 独立逐标签filter精确频率及误差/召回/质量守恒断言，缺模型失败；V1 1080组合、边界；V2 输入/生成器、三种计数对照表与误差计数；V3 真实离线1440/320，严格阈值边界/上限/非法输入及清旧结果和截图。node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://people.csail.mit.edu/rrw/6.045-2020/encalgs-mg.pdf — Misra–Gries有限槽综述及频率估计需求。
- https://people.iith.ac.in/aravind/Files-CS5120/pc-lec15-misra-gries.pdf — k计数槽及误差。
- https://www.cs.utexas.edu/~ecprice/courses/sublinear/scribe/lec8.pdf — 流式高频与估计。
