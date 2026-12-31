# P696 正一与负一
需求：高中/大学几何学习者比较 Ceva 和 Menelaus 有向线段内外分，防止混淆乘积符号；打开 index.html，手动比值或自动求第三个，五种示例。固定非退化三角形 A=(0,0),B=(6,0),C=(2,4)，分点由 (U+rV)/(1+r) 定义，其中 r=UD/DV；0 是顶点、−1 非有限点、无穷值排除。数值输入有限，近0或−1拒绝。乘积+1时三条 cevian 有有限共点或全平行；−1时三分点共线。共点用重心坐标 [rs,1,r]，总和近零表示平行；比较容差1e-9，而非符号证明。视图自适应至可见构造。
- https://math.osu.edu/sites/math.osu.edu/files/ceva-menelaus.pdf#page=4 — 有向长度、外分、Ceva 平行特例。
- https://www.math.stonybrook.edu/~scott/mat360.spr04/cindy/MenelausCeva.html — Ceva/Menelaus 符号。
- https://gkfweb.math.illinois.edu/public403/affine/meneceva.html — 向量与射影形式导出。
V0 缺核心红测；V1/V2 独立 Cartesian 三点齐次行列式及三线系数行列式复算，512组合和显式平行/退化断言；V3 两尺寸真实离线浏览器5预设、自动求值、非法清空、恢复。复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
