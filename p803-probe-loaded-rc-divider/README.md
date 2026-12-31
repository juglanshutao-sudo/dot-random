# 电阻分压：并联 RC 读出负载

理想电阻分压的有限输入电阻与电容引起的增益、相位。

双击 index.html，无联网依赖。

## 原理与范围
H=Vout/Vin=1/[1+R₁/R₂+R₁/Rp+jωR₁Cp]；H空载=1/(1+R₁/R₂)，时间常数 τ=R₁Cp/(1+R₁/R₂+R₁/Rp)。

理想正弦稳态读出负载数学模型，R₁、R₂纯电阻，Rp、Cp并联且只跨输出节点；单位 kΩ·pF=10⁻⁹s，无真实仪器选型、调试、补偿或测量安全建议。图横轴频率对数10–10⁷，纵轴加载与无加载电压幅值比。

## 需求依据
NJIT、Colorado 与 MIT 实验教学公开展示有限读出阻抗使电阻分压变成频率相关响应，是基础电路测量模型。

## 参考
- [NJIT Input impedance](https://ecelabs.njit.edu/ece291/lab7.php)
- [Colorado Filters](https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab3/)
- [MIT measurement loading](https://courses.media.mit.edu/2022spring/mas836/lab/lab1.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
