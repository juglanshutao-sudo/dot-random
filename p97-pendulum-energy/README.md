# P97 摆钟守恒实验
双击 index.html 离线比较无阻尼非线性单摆的三种积分方法。不使用外部资源或真实硬件。
## 真实参照和需求
- [Duke: Numerical Methods and the Dampened, Driven Pendulum](https://webhome.phy.duke.edu/~mbe9/data_science/pendulum/numerical_methods_and_the_dampened_driven_pendulum.pdf)：Euler能量增长及Euler–Cromer方法，公开数值教学实验。
- [UMD: Numerical Integration](https://physics.umd.edu/hep/drew/numerical_integration.html)：显式与半隐Euler更新次序，守恒问题。
- [UMD: Simple Pendulum](https://physics.umd.edu/hep/drew/waves/pendulum1.html)：公开交互示例展示不同数值法的单摆能量、小角解析解。
## 模型
归一时间 τ=t√(g/L)，归一角速度 ω=dθ/dτ，θ′=ω，ω′=−sinθ，初角0–170°、初ω0。E=ω²/2+2sin²(θ/2)，理想无阻尼无驱动的归一能量守恒。显式Euler先前状态分别更新；半隐Euler先更新ω后用新ω更新θ；RK4四阶段。三法共享同网格与终点（最后不足整步缩短），不等计算成本（RK4每步四次斜率）。dt .005–.2，T .02–100。θ未折叠到[-π,π]。能量的微小误差不证明相位准确；小角解析θ≈θ₀cosτ仅θ₀≤10°显示，并非真实非线性解析解，长时仍会相位偏差。零初始能量时相对误差未定义而非无穷或零。
## 实测
node experiment.cjs，初角5/45/140°×dt .02/.05/.1×三法，所有终点τ=80，共27轨迹（9组配对），完整统计见 evidence/experiment.csv。九组均RK4最大绝对能量误差最小、半隐居中、显式最大；例如45°/dt=.1 三法最大ΔE分别4.0464、.014774、2.607e−6。显式5°/dt=.1在时间80的能量误差2.02925，使初始E=.003805的理想小振荡出现数值翻转。半隐Euler最终误差可正可负（5°/.1 负2.48e−5、45°/.1 正7.46e−4），不是严格守恒；RK4也不严格守恒（140°/.1 终点误差−8.98e−6），不能由本实验宣称长期普遍最优。只对测试条件的逐样点最大误差、RMS 和终点偏差作比较；不以能量误差代替真实相位、轨迹误差。固定实验用单位归一模型，不实际机械安全分析。
## V0–V3实际迭代
V0测试先失败再实现三法和能量，6/6；V1摆位置与时间滑块、角度及能量曲线；V2 27轨迹统计与轨迹CSV；V3零能量、空值失效、真实Chromium小角线、选时、CSV、390px截图。
node build.cjs；node --test test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含测试记录、双屏截图和原始实验表。待独立复核。
