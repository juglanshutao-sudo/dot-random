# 频数薄片
打开 index.html，修改 w=1..128、d=1..8、N=1..30000、种子0..2^32−1，选择合成分布。对比128键的真实计数和估计、查询槽计数；极端冲突令每个键估计=N，包括从未出现的127。本实现只允许非负+1更新。与Bloom filter不同，返回的是频数而非存在判断。
## 方法与实验
流键0..63，查询域0..127，使用LCG生成流，此处哈希以seed+1000生成行参数 a∈[1,256], b∈[0,256]，h(x)=((ax+b)%257)%w。理想定理需要行独立且通用哈希，确定性LCG、取模和有限实验不证明其条件。表存储计数器 w*d；JS对象开销未测。精确基线128槽，故小域不宣称节省总体内存。条件成立时 w=ceil(e/ε)、d=ceil(ln(1/δ))给单键概率误差界 εN，不是逐键同时成功保证。
16种子×3分布×3宽×2深=288组；每组4096项。evidence/experiment.json 保存参数、真实计数、估计、误差、槽和矩阵，可用 node experiment.cjs 复现；实验平均误差和最大误差见 experiment-summary.txt。288组无负误差。50个独立流直接逐键Filter作为真实频数基线。
## 公开需求/参照
- Rutgers 原始论文技术报告 https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2003/2003-20.html ：数据流频率摘要。
- Stanford CS368 Assignment 2 https://web.stanford.edu/class/cs368/programming/prog-2.html ：公开实现、实际误差和内存比较练习，证明真实教学需求。
- Redis 官方 Count-Min Sketch https://redis.io/docs/latest/develop/data-types/probabilistic/count-min-sketch/ ：现实频数用例，碰撞过高计数。不兼容Redis协议。
## 迭代
V0先写碰撞、精确计数及非法参数测试未实现失败；V1完成模型和固定实验；V2真实频数图/逐键检查；V3失效清空与真实双视口离线测试。node build.cjs、node --test test.cjs、CHROME_BIN=... python browser_test.py；作者测试非独立评审。
