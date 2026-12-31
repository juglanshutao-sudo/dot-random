# 无驱动 Duffing：硬化与软化周期

束缚立方恢复力振子的能量积分、RK4过零周期及近似。

双击 index.html，无联网依赖。

## 原理与范围
令初始 u=1、u′=0，u″+u+qu³=0；E=u′²/2+u²/2+qu⁴/4 守恒。令 u=sinθ，T=4∫₀^(π/2) [1+q(1+sin²θ)/2]^(−1/2)dθ；RK4第一次从正向下过零的时间×4。

归一化无驱动无阻尼，软化 q>−1 保持束缚轨道；这里 q≥−0.95，严禁将软化模型外推到越过势垒。RK4过零线性插值有事件定位误差；一阶微扰 T≈2π(1−3q/8) 仅 |q|≪1，强硬化可给不物理负周期，保留反例。图横轴 q，纵轴周期。

## 需求依据
UC Davis 教学论文直接推导 Duffing 能量轨道周期；SDSU、Wisconsin 的非线性振动讲义给出微扰近似。

## 参考
- [UC Davis Duffing period](https://biello.faculty.ucdavis.edu/wp-content/uploads/sites/588/2020/09/the_period_of_the_duffing_oscillator.pdf)
- [SDSU perturbation methods](https://jmahaffy.sdsu.edu/courses/f21/math537/beamer/perturb.pdf)
- [Wisconsin nonlinear oscillator](https://pages.physics.wisc.edu/~bruch/p14fl20.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 独立有限网格实验
运行 python oracle.py（SciPy ellipk 与 solve_ivp 事件定位），10个 q × 3档 Simpson N × 3档 RK4 Δt，共90组。独立椭圆积分与自适应 ODE 的周期均相符。Simpson N=16/64/256 最大绝对周期差约 5.339×10⁻⁵ / 2.665×10⁻¹⁵ / 1.066×10⁻¹⁴；浮点舍入意味着最细并非总更准。RK4 Δt=0.005/0.025/0.1 最大周期差约 8.410×10⁻⁹ / 1.435×10⁻⁶ / 7.402×10⁻⁵。q=3 的一阶微扰产生负周期（9个组合），明确展示超出微扰域的反例；不宣称上述有限网格是全域误差界。
