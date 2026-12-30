# P584 索迪双圆 v0.1.0
需求：初学相切圆几何容易将减号解一律理解为包围圆；改变半径检验正、负、零曲率并直接观察几何。
参考（实际检索）：
- https://mathworld.wolfram.com/DescartesCircleTheorem.html — 有符号曲率，两解不同情形
- https://mathworld.wolfram.com/SoddyCircles.html — 外解切线退化
- https://sites.math.rutgers.edu/~elj44/DescartesCircleThm_20220124.pdf — 定理二次方程推导
- https://projects.ias.edu/pcmi/hstp/resources/circlepacking/paper.html — 数学教学圆填充
三给定圆心构成边长 r_i+r_j 的三角形；将第一圆放原点第二圆沿x轴，第三圆由距离方程定位。曲率 k=sum ±2sqrt(pair sums)，有符号半径1/k。第四圆心由三个距离平方相减线性解，内切取绝对 |r_i+t|。当 |k|<1e−8 用近退化切线形式，严格零例为 r=1,1,.25；负解1,1,1 包围，正解1,1,.1 外切。视图聚焦或全部，可能裁切大圆，输入0.1–5。近退化浮点取消误差可能放大，不许诺极端精度。
V0 核心缺失红测；V1 两曲率及圆心；V2 1000原始随机三元半径，几何距离相切独立核对及 Descartes 曲率恒等式，专门验证正负零与切线距离。V3 Chromium 1440/320 三分支、切换视图、陈旧清除、无效输入及无横溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
