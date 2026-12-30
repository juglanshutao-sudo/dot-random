# 毛细升降标尺 P450
离线打开 index.html。为课堂理解细圆管毛细现象、润湿/不润湿与液面高差符号的真实需求设计。
- UT Austin [Jurin's Law](https://farside.ph.utexas.edu/teaching/336L/Fluid/node45.html) 方程及下降实例。
- MIT [Interfacial Phenomena](https://ocw.mit.edu/courses/18-357-interfacial-phenomena-fall-2010/04759cfc15c79928ca9f72a18b3864dd_MIT18_357F10_lec_all.pdf) 第8章用能量、压力、力平衡推导；小于毛细长度时近似球冠。
- OpenStax [Surface Tension and Capillary Action](https://openstax.org/books/college-physics-2e/pages/11-8-cohesion-and-adhesion-in-liquids-surface-tension-and-capillary-action) 课堂解释上升和下降。
输入 r=0.01–10 mm，σ=1–100 mN/m，Δρ=100–2000 kg/m³，θ=0–180°（液相内角），g=9.81。h 向上为正，液相减气相压力在上升时为负；90°单独精确置零。Bo=(r/毛细长度)²，<=0.1 只是本页保守提示而非精度保证。几何示意采用竖直高度按 cosθ 缩放、示意弯月面夸张。忽略端部、弯月面体积、润湿滞后和动态流动。仅理想静力学教学，不用于真实工艺。
复现：node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
