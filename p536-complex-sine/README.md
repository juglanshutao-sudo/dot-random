# P536 复正弦折叠图 v0.1.0
需求：复变函数课程的初学者通常只熟悉实正弦；可对照 z/w 网格观察椭圆、双曲线、退化与临界点。三档实部域和三档虚部高度，探针可数值输入及左图点击，导数模和面积倍率随输入更新。超界拒绝，改参数清旧结果。两个图独立等比例坐标，不能直接比较绝对像素长度。
参考（网站查证）：
- https://dlmf.nist.gov/4.15 — NIST 复正弦网格、条带映射
- https://www.math.drexel.edu/~tolya/sinz%20mapping%20strip%20onto%20quadrant.pdf — 网格映射推导
- https://sites.math.rutgers.edu/~cl1412/courses/503f/CA1028.pdf — 条带映射至割线平面
- https://case.ntu.edu.tw/CASTUDIO/Files/speech/Ref/CS0101S2B01_12.pdf — 共形性及临界
公式：sin z=sin x cosh y+i cos x sinh y；cos z=cos x cosh y−i sin x sinh y；临界点 x=π/2+kπ,y=0，映到±1；Jacobian=|cos z|²。固定 x 或 y 的退化情形不能一般称双曲线或椭圆。离散采样每网格线161点，图仅示意，不计算逆函数。
V0 模块缺失红测；V1 实现；V2 861点独立 exp 公式、中心差分导数、映射对称性和临界点校验；V3 实际离线 Chromium 1440/320 9档、临界探针、拒绝超界、鼠标/触屏友好点击和无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
