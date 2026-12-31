# 高斯光场：波前相位与束宽

二维横向近轴数学场的复 q 参数、强度及相位；独立 FFT 对照。

双击 index.html，无联网依赖。

## 原理与范围
归一二维近轴场 U(ρ,ζ)=(1+iζ)⁻¹ exp[−ρ²/(1+iζ)]（去载波），w=√(1+ζ²)，中心强度=1/w²；曲率相位系数 ζ/(1+ζ²)，Gouy=−atan ζ。FFT 推进乘 exp[−iζ(kₓ²+kᵧ²)/4]。

纯数学波动光学、理想圆对称自由传播、标量近轴近似；无实际光源、波长、功率、聚焦/实验参数或器件建议。图为横截线相对初始中心强度（非全场概率），相位采用去载波约定；周期数值盒会发生回绕，观察窗口有限。

## 需求依据
Oregon及Michigan State光学讲义以复q、束腰、曲率和Gouy相位为基础；MIT数学近轴讲义给出自由传播方程；2D FFT实验检查复相位和窗宽敏感性。

## 参考
- [Oregon optics notes](https://atomoptics.uoregon.edu/~dsteck/teaching/optics/optics-notes.pdf)
- [MSU Gaussian beam optics](https://web.pa.msu.edu/courses/2010fall/PHY431/PostNotes/PHY431-Notes-GaussianBeamOptics.pdf)
- [MIT paraxial approximation](https://math.mit.edu/classes/18.376/Notes/LectureTopics18376.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

## 独立数值探索
运行 python oracle.py（NumPy、Node）。72 个独立2D FFT网格，ζ=−5,−2,0,1,3,5，L=4,8,12,20，N=64,128,256；直接交叉核对JS中心强度、相位和解析式。L=20,N=256 在本组中最大中央复场误差2.2511e−16；L=4,N=256,ζ=5 的中央复场误差0.0907385，但全部网格总功率差≤4.4409e−16。周期回绕可污染复场，即使功率几乎无损；功率守恒不能证明场精度。只报告本实验有限网格结果。原始数值 reference.csv、experiment.json、oracle-tests.txt。
