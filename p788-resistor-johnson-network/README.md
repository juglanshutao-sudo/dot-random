# 电阻热噪声：串并联等效谱

经典 Johnson–Nyquist 白噪声的开路电压谱与等效温度。

双击 index.html，无联网依赖。

## 原理与范围
经典单边电压 PSD Sv=4kBTR（V²/Hz）；串联独立电压谱相加；并联独立电流谱相加后乘 R并²，RMS=√(SvB)。ASD=√Sv。

理想电阻各自处于给定温度，噪声独立、经典低频白噪声模型、理想开路读出和矩形单边频带；不涉及实际放大器、电路调参或测量设备。图横轴理想积分频宽0–B，纵轴 nV RMS，不将谱密度和 RMS 混为同单位。

## 需求依据
Stanford 的谱密度课程明确区分单边双边约定；MIT 讲义给出 Johnson 电压谱，Illinois 讲义从 Thevenin/Norton 讨论等效噪声。

## 参考
- [Stanford PSD conventions](https://linqs.stanford.edu/EducationalModules/2026_QuantumHardware/m33.html)
- [MIT Johnson noise](https://ocw.mit.edu/courses/6-777j-design-and-fabrication-of-microelectromechanical-devices-spring-2007/9976d4ab39b0e55c81f8eda5eb663f27_07lecture18.pdf)
- [Illinois Stochastic Systems noise](https://maxim.ece.illinois.edu/teaching/spring16/notes/lec06.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
