# 带符号草图
Aarhus研究论文、Rice概率算法讲义、Stanford CS368算法课程介绍CountSketch对turnstile流的符号哈希中位数。这里区别于P78非负Count-Min单向估计：标签0–31，净值可负，0–200次整数增量−20至20，w2–32，d1/3/5/7，32位非负种子。符号和桶由确定性32位混合函数派生，纯教学，不证明理论所需独立哈希性质。每次d槽加sign×delta；读回乘sign取中位数。全频表另计。实际净非零标签间每行 unordered pair 同桶记一次碰撞；MAE全32标签，含零值标签。估计误差可双向，绝不宣称无碰撞或概率/时间保证。
## 探索
216合成实例：宽2/8/32、行1/3/7、稀疏/密集/偏斜、种子1–8，每次120次更新。逐行聚合最终真频重建原桶交叉核验；统计全标签平均误差、最大误差、活跃标签对碰撞与精确查询数。原始数据和摘要均在 evidence 目录；若存在 experiment.json.gz，gzip -dc 恢复原JSON并用 experiment.sha256 核验，node experiment.cjs 重跑。结论仅限该有限设定。
## V0–V3
V0 独立filter净值与按最终真值聚合桶+中位数核验先红；V1 360组种子，负净值、完全抵消、边界，真实实验；V2 交互参数/全标签与桶/误差计数；V3 实际离线1440/320，负值、空流、200更新×7行、非法、清旧及截图。node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://cs.au.dk/~larsen/papers/CountSketchMedian3.pdf — turnstile模型、CountSketch误差研究。
- https://www.cs.rice.edu/~as143/COMP480_580_Spring20/scribe/lect10.pdf — 有符号流与双侧误差需求。
- https://cs368-stanford.github.io/spring2022/lectures/lec8.pdf — 符号哈希和中位数教学。
