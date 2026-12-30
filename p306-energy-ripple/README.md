# 飞轮能量波动账
理想惯性体I，能量中点参考速度ω0、峰谷动能差ΔE。q=ΔE/(Iω0²)，Emax/min=E0±ΔE/2，ωmax/min=ω0√(1±q)。真正速度极值均值ωmean≠ω0，Cs=(ωmax−ωmin)/ωmean，ΔE=Iωmean²Cs为精确关系；用ω0替代才有近似Cs≈q。稳定精确Cs=2q/(1+√(1−q²))、误差=q³/(1+√(1−q²))²。q=1数学零速，q>1负动能不物理。曲线为假想余弦能量周期、非真实转矩时程，仅教学不实际设计或安全认证。
公开需求及核实参照：
- Amrita Virtual Lab flywheel self-evaluation，速度波动系数和能量差问题：https://vlab.amrita.edu/index.php?brch=270&cnt=3&sim=1677&sub=77
- University of Tennessee rotational kinetic energy ½Iω²：https://labs.phys.utk.edu/mbreinig/phys221core/modules/m6/energy_and_angular_momentum.html
- MIT Materials for Flywheels kinetic energy classroom sheet：https://web.mit.edu/course/3/3.11/www/vg/flywheel.pdf#page=1
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。

v0.1.1：以Number最短往返规范十进制值拆分BigInt尾数及指数，精确形成Iω0²±ΔE再转浮点；分类由差值BigInt符号，不吞相邻合法非零状态。Emin及ωmin直接从精确差计算；图用两极能量比乘cos²/sin²，避免图与边界不一致。趋近零速按钮遇不可精确表示容量时取不超过边界的可表示近似并明确仍非停止。不保证超过Number可表示精度的输入。复现.2/.1/.002精确零、相邻低值Emin=2e−19、相邻高值无解，保留红证据；7/7单测、真实双宽全部通过。
