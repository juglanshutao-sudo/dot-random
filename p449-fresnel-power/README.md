# 偏振界面能量谱 (P449)
直接打开 index.html，无外部资源加载。真实课堂与基础光学需求：光学界面功率不是固定法向反射率；s 与 p 偏振、角度和折射率决定透射与反射。
- University of Arizona [Fresnel Equations](https://webs.optics.arizona.edu/gsmith/Fresnel.html) 说明折射界面、偏振以及功率系数。
- MIT [Fresnel Equations and EM Power Flow](https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/082040cbe101109ac9f87e94a75ea5b5_MIT6_007S11_lec33.pdf) 非磁性界面 Brewster 角、功率流。
- Vanderbilt [Basic Optics](https://www.vanderbilt.edu/vbc/bme285/module3/) 反射/透射总功率守恒以及偏振。
- OpenStax [Polarization](https://openstax.org/books/university-physics-volume-3/pages/1-7-polarization) Brewster 角教育实例。
## 实验
6 对折射率×14固定角 + 可定义5个Brewster角 + 3组临界三点 = 98。每个样本比较精确 Rs,Rp 与法向 R₀ 的绝对差（单位为功率比例；乘100即百分点）；完整数据含 Ts,Tp，独立高精度 mpmath 检验，参考临界角用角度域判别。接近临界的余弦通过 sin(c+t)sin(c−t) 差平方重写以减少数值消减；临界角恰等于 JS 求得值时设 T=0，物理参考差可能在双精度舍入级临界角被放大。本工具仅有限域 1≤n≤3 和 0°≤θ≤89.9°。n相同时材料界面不存在，任意入射均无反射，Brewster 角无唯一值；全反射仅无法向传播功率，未建模相位和倏逝场。
不用于实际仪器光学设计。复现 node build.cjs; node test.cjs; node experiment.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py.
