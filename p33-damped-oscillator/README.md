# 阻尼振子试验舱 · P33（探索研发）
双击 index.html，选择参数和积分器曲线，查看位移、能量与逐采样点误差，导出真实轨迹 CSV。仅讨论线性单自由度、单位质量、无外力的自由振动，不替代实际振动设备或结构分析。所有资源内嵌；未使用外部素材。

## 来源与真实需求
1. [Herman, Simple Harmonic Oscillators](https://math.libretexts.org/Bookshelves/Differential_Equations/A_First_Course_in_Differential_Equations_for_Scientists_and_Engineers_%28Herman%29/02%253A_Second_Order_ODEs/2.03%253A_Simple_Harmonic_Oscillators)：真实工程建模需求，弹簧-质量-阻尼系统及三类阻尼方程；需求证据来自教学材料，不是虚构访谈或真实设备验证。
2. [Chasnov, Numerical Methods, Initial Value Problems](https://math.libretexts.org/Bookshelves/Applied_Mathematics/Numerical_Methods_%28Chasnov%29/07%3A_Ordinary_Differential_Equations/7.02%3A_Numerical_Methods_-_Initial_Value_Problem)：Euler 与 RK 方法；本项目固定步长，不模拟自适应求解器。
3. [Brorson, Example: the simple harmonic oscillator](https://math.libretexts.org/Bookshelves/Differential_Equations/Numerically_Solving_Ordinary_Differential_Equations_%28Brorson%29/04%3A_Predictor-corrector_methods_and_Runge-Kutta/4.08%3A_Example_-_the_simple_harmonic_oscillator)：同一轨迹以两种步长比较 RK4 的实际教学示例；本项目加入不同阻尼比及能量误差。

## 可证伪研究
m=1，ODE x″+2ζω₀x′+ω₀²x=0；使用解析根解作为基准。临界阻尼附近 |ζ²−1|<1e−12 使用重根公式；在所限参数内是近临界近似而非任意精度。E=(v²+ω₀²x²)/2，因此 dE/dt=−2ζω₀v²≤0。比较显式 Euler、半隐式 Euler（先速度、后位置，阻尼显式）、经典四阶 RK。
假设事前固定：同初值及网格下 RK4 位移 RMS 至少 20/25 个参数组严格小于两种一阶方法；无阻尼 h=.2s 时显式 Euler 末能高于初能（若任一条件不满足，记录反例）。
控制：ω₀=2、x₀=1、v₀=0、T=10；ζ∈{0,.05,.2,1,2}、h∈{.025,.05,.1,.2,.4}；同一采样网格，若 T/h 非整数最后执行短步。每格三法共 75 个方法结果。指标为位移等权采样 RMS、max、末误差、末/初能、机械能上升步数；上升容差 1e−10·max(1, Eprev)，零初能比值为不可定义。
真实执行 node experiment.cjs 输出 [CSV](evidence/grid.csv) 与 [JSON](evidence/experiment.json)：
- 25/25 RK4 同时严格优于两种 Euler；显式 Euler 末能增长超过1% 的组合 12/25。
- ζ=0、h=.2：三法 RMS 分别 11.3464m、0.19311m、0.00168767m；末能比例分别 1670.704、0.966765、0.997216；能量上升步数 50、24、0。
- 支持这两项限定假设。RK4 每步需四次导数，不证明单位运行成本最优；半隐式法也不是任意步长稳定，不将本结果推广到强刚性、非线性或强迫振动。

## 阶段与边界
V0：测试先行（v0-red.txt，缺模型失败），实现三类解析式、三个积分器、能量指标后 7 个模型测试通过。V1：内嵌模型和图形界面，逐点检视和曲线开关、CSV。V2：参数修改后清空陈旧结果、无效值拒绝、零能量无比值；实际浏览器证据以测试日志为准。V3：25 组参数的可复现研究及限定结论；没有把数值实验说成真实设备试验。
复现：node build.cjs；node --test test.cjs；node experiment.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。浏览器输出 evidence/desktop.png、mobile.png 与 browser-tests.txt。作者验证不等同独立评审，待独立复审。
