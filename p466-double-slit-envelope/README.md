# 双缝包络缺级台 P466
直接打开 index.html，理想同相单色双缝远场课堂演示。
- OpenStax [Double-Slit Diffraction](https://openstax.org/books/university-physics-volume-3/pages/4-3-double-slit-diffraction) 真实课程需求、有限缝宽乘积式和缺级。
- Oregon State [Combined Interference & Diffraction](https://lipa.physics.oregonstate.edu/sec_combined.html) 对应零点/名义峰的练习。
- UT Knoxville [Slit Interference](https://labs.phys.utk.edu/mbreinig/phys421/modules/m6/Slit%20interference.html) 单缝 sinc 与双缝调制。
- MIT [Interference/diffraction](https://www.mit.edu/~ashrstnv/interference.html) 远场表达式。
λ=400–700 nm、a=.5–50 μm、中心距离d=1–100 μm且 d>a、观察半角1–45°；统一用μm，横轴 sinθ。用 sinc²×cos²归一化，名义干涉级不等同真正局部极大。m·a/d 距最近非零整数≤1e−10 标为数值缺级；不把容差内值强行设为零。观察区的全部正级计数、负级对称；表最多0–12正级，图以每周期至少约32等分样本，名义边界角浮点容差1e−12。仅理想方程，非真实光学仪器设置。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
