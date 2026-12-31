# 计数布隆过滤器
普通Bloom只插入不删除，计数Bloom以计数代替位，可在确知存在时删除。现实需求来自波士顿大学缓存讲义（动态文档集合的删除）及Hadoop实际API；区别既有P46静态Bloom。三个参考：
- https://www.arl.wustl.edu/projects/fpx/cse535/lecture/cse535_lecture5_Bloom.pdf — 位共享与计数删除。
- https://www.cs.bu.edu/fac/byers/courses/559/F07/SCRIBE/scribe-notes-10-1.pdf — cache删除需求。
- https://hadoop.apache.org/docs/stable3/api/org/apache/hadoop/util/bloom/CountingBloomFilter.html — 计数过滤器接口及近似计数。
输入有限标签0–31，300次内合法+1/-1，精确多重集只为安全检查及对照，重复哈希位每次计入。非独立哈希概率分析，非固定宽计数器，不声称总体误报保证。
## V0–V3
V0先写独立最终重数聚合成桶的测试，缺模块实际红；V1逐次更新实现，240组独立最终聚合与每标签估计复核，非法删除拒绝。V2 216个真实生成案例，桶8/32/128、哈希1/3/5、种子1–12、22次插入，保留/删除前15份；删除场景汇总缺席查询927次/桶宽，计数误报710/126/23，普通误报884/624/378。有限样本分母明确；数据见experiment.json。V3 自包含界面、输入改动清陈旧、离线双宽浏览器检查。
复现：node test.cjs；node experiment.cjs；node build.cjs；CHROME_BIN=<chromium> python browser_test.py。
