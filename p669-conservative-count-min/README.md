# 保守更新草图
现实需求：计数内存受限时，CMS只增流可以通过保守更新减少估计过高；与P78标准CMS及P637带符号CountSketch不同。
- https://dsf.berkeley.edu/cs286/papers/countmin-latin2004.pdf 原始CMS更新和频率估计。
- https://www.cs.purdue.edu/homes/spa/courses/pg17/mu-book.pdf 加权保守更新定义。
- https://dimacs.rutgers.edu/~graham/ssbd/ssbd3.pdf 只增限制、非线性更新。
有限32标签，300更新、正整数1–100，无溢出；同哈希和同输入。精确频表独立，不计入草图存储。计数改写不能换算耗时；无理论随机哈希假设。
V0先写oracle，缺模块红；V1 240组独立逐单位更新及直接频数聚合标准桶，检查真值≤保守≤标准；V2实际实验144案，宽4/16/64、行2/4/6、种子1–8、均匀/偏斜，各200次加权更新；每组平均两种MAE与写次数见evidence/experiment-summary.txt，全部实际流和指标见experiment.json，仅对这些样本。V3真实离线双宽、失效清理、错误及空流。
复现 node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
