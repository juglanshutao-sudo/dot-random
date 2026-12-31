# 旋转单环：磁通与感生电动势

单匝平面理想回路的角度相位、导数符号和数值差分。

双击 index.html，无联网依赖。

## 原理与范围
Φ=BA cosθ；θ(t)=θ₀+ωt；ℰ=−dΦ/dt=BAω sinθ。独立中央差分：−[Φ(t+Δt)−Φ(t−Δt)]/(2Δt)。

均匀恒定磁场与单匝理想平面回路，仅计算磁通和电动势，不计算电流及实际发电装置；频率符号规定角度增减，θ 是面积法线的角度而非回路平面角。曲线横轴 θ 0–360°，分别按各峰值归一化（零磁场/零频时相应曲线取零）。

## 需求依据
UMD 的电磁感应讲义以及 UMass 实验教材明确将方向变化和磁通导数联系起来。

## 参考
- [UMD 电磁感应课堂讲义](https://www.physics.umd.edu/hep/drew/phys270/Chapter%2029%20-%20Induction%20notes.pdf)
- [UMass Faraday 实验](https://people.umass.edu/physlabs/labresources/P184/manuals/Ex5_184_Faraday.pdf)
- [MSU 电动势与磁通课程](https://openbooks.lib.msu.edu/collegephysics/chapter/induced-emf-and-magnetic-flux/)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
