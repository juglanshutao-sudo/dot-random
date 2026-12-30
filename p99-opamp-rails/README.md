# P99 运放剪幅台
直接打开 index.html 完全离线。理想运算放大器静态负反馈教学，绝不提供真实设备接线、选型或安全保证。
## 核实参照和需求
- [Northwestern Mechatronics: Op-Amps](https://hades.mech.northwestern.edu/index.php/Operational_Amplifiers_%28Op-Amps%29)：反馈、输入虚短、供电轨饱和及实际摆幅限制。
- [NJIT ECE371 Lab1](https://ecelabs.njit.edu/ece371/lab1.html)：公开实验要求反相/同相增益、传输函数和饱和模拟，是本项目实际需求。
- [Rice ELEC243 Lab5.2](https://www.ece.rice.edu/~jdw/243_lab/exp5.2.html)：反相与非反相负反馈配置，正弦输入输出增益和波形观察。
## 模型
理想无限开环增益、零输入电流、零输出阻抗，负反馈反相 G=−Rf/Ri（+端接地），同相G=1+Rf/Rg（+端为Vin、Rg接地）。未限幅目标 G·Vin，输出 clamp 到指定负/正供电轨。饱和时反相 V−=(Rf Vi+Ri Vo)/(Ri+Rf)，同相 V−=Rg Vo/(Rg+Rf)，所以虚短通常失效；KCL仍成立。输入线性区间是两个轨除以增益之后的较小/较大值，包含边界。饱和判据允许8ε相对尺度舍入容差，但输出严格硬限幅。输入信号 offset+A sin(2πτ)，τ∈[0,1]，使用401点；图中夹断信息以理想静态关系为准，不是时域动态频响。默认反相 Ri10k,Rf20k,轨±5，输入4V峰值，+4V时目标−8V，实际−5V，V−1V，虚短不成立；同相增益3，+2V时目标6、实际5、V−5/3V。
Ri/Rf .1–1000kΩ，负轨−30至−.1V，正轨 .1–30V，偏置±30V，A 0–30V。忽略真实共模输入范围、输出摆幅余量、电流限制、有限增益/带宽、转换速率、失真、过载恢复、电源偏差及实际负载，不用于真实设计或安全。
## V0–V3实做
V0 6项测试先失败，后实现理想模型验证。V1反馈接法与两节点、输入/目标/限幅输出波形。V2传输特性及线性输入上下阈值、虚短偏差。V3真实Chromium反相、同相、限幅、小信号、零幅与空值失效及390px。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。证据 evidence，待独立复核。
