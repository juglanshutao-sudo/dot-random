# 偏心圆柱电容：几何与同心极限

理想无限长偏心圆柱的电容公式与数值稳定性。

双击 index.html，无联网依赖。

## 原理与范围
C′=2πε/acosh[(a²+b²−e²)/(2ab)]，e<b−a；同心 e=0 ⇒ C′=2πε/ln(b/a)。用 acosh(1+z)=2asinh√(z/2) 避免近接触减法。

理想无限长圆柱、均匀线性介质，不考虑边缘效应、击穿、实际电压和设备。半径比/偏心比为无量纲，C′ 为每米长度电容。图横轴偏心距/间隙 0–0.95，纵轴与同心 C′ 相除。

## 需求依据
UVA 电磁学讲义从二维等势圆推导偏心圆柱电容；同心极限是大学高斯定律常见课堂问题。

## 参考
- [UVA 二维偏心柱等势圆](https://galileoandeinstein.phys.virginia.edu/Elec_Mag/2022_Lectures/EM_15_2D_Electrostatics_Complex_Var_2.html)
- [FIU 偏心柱电容公式](https://web.eng.fiu.edu/LEVY/images/EML3222/EML3222-Handouts%20file.pdf)
- [UT Austin 同心柱极限](https://farside.ph.utexas.edu/teaching/355/Surveyhtml/node84.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
