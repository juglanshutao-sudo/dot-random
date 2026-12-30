# 双悬挂惯量账 P499
离线理想 Atwood 惯量课堂数值实验。
- MIT [Worked Example Atwood Machine](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-10-rotational-motion/31-4-worked-example-atwood-machine/) 带惯量滑轮受力例题。
- Alabama [Rotational Dynamics](https://www.pages.physics.ua.edu/faculty/fabi/ph101/classnotes/8RotD101.pdf#page=10) 运动方程和惯量。
- Maryland [Atwood Heavy Pulley](https://lecdem.physics.umd.edu/highlight-atwood.html) 教学真实重滑轮惯量区别。
m₁/m₂ 0.1–10kg，R=.01–1m，I=0–1kg·m²。右侧下行a为正；左侧反向，顺时针α=a/R。等质量时a=0，零惯量时张力相等。以I/R²为等效转动质量，图给固定质量和比值的通用缩减系数，避免平衡态0/0。能量核对假设沿加速度方向位移0.1m，初态静止；当a=0时势能差及动能变化均为0，是方程平衡核算不是运动发生。仅理想轻绳、固定无摩擦轴、无滑动，不指导真实悬挂、设备、起吊或承载。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
