# 圆膜零点收敛谱 P497
直接打开 index.html，无音频或实际声学设备。本征函数零点是圆形域 PDE 真实教学问题。
- NIST [DLMF 10.9](https://dlmf.nist.gov/10.9) 整数 Bessel 积分表示。
- NIST [DLMF 10.21](https://dlmf.nist.gov/10.21) McMahon 零点渐近展开。
- SDSU [Vibrating Circular Membrane](https://jmahaffy.sdsu.edu/courses/s17/math531/beamer/circmem-04.pdf#page=5) 固定边界的 Bessel 本征零点。
- MIT [Cylindrical separability — Bessel functions](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-analysis-and-numerics-fall-2014/d1683dc2ee36c5bc051c41da64f3ca08_MIT18_303F14_Lec9.pdf) 圆域 PDE 边界条件。
m=0–5，n=1–6；512点周期梯形求 Bessel 积分，x=.05至34.95、步长.1寻找前6个符号变化括区，再48次二分；不把原点根算作正零点。独立50位 mpmath.besseljzero 对全部36参考值校核，数值根扫描非严格证明。低积分分段仅在同一参考括区内验证，缺符号变化报未找到，不能声称低分段找全谱；保存每个根的分段、括区、残差、渐近首项/修正误差。单位圆节点圆为前n−1根与当前根之比，m>0的 cos(mθ) 节点是m条直径。无音频生成或设备。复现 node build.cjs；node test.cjs；node experiment.cjs；python oracle.py；CHROME_BIN=/path/to/chromium python browser_test.py。
