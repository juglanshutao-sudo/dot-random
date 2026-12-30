# P163 微差电桥台
双击 index.html 完全离线，理想惠斯通电桥平衡、传感电阻与灵敏度教学。
## 核实参照和需求
- [Penn State ME345 Strain Gages](https://www.me.psu.edu/cimbala/me345/lectures/strain_gages.pdf)：电桥差分精确关系、理想无限输入阻抗和电阻变化。
- [University of Maryland Wheatstone bridge simulation](https://terpconnect.umd.edu/~toh/ElectroSim/Wheatstone.html)：两分压器、平衡、传感小变化，公开教学模拟需求。
- [Purdue Physics 271L Wheatstone Bridge](https://www.physics.purdue.edu/~clarkt/Courses/Physics271L/Exp5/Exp5.html)：真实公开课堂实验要求利用平衡计算未知电阻，测量桥路。
## 模型
Vs相对底部0；R1左上、R2左下、R3右上、R4右下。输出 Vout=VL−VR，VL=VsR2/(R1+R2)，VR=VsR4/(R3+R4)，基准电桥平衡需 R2R3=R1R4，R4*=R2R3/R1。Vs=0时输出为0，不能据此判定电阻比是否平衡。
令 dR=R4·变化%/100，变化后R4'=R4+dR。精确基准差采用化简公式 ΔV=−Vs R3 dR/[(R3+R4)(R3+R4+dR)]（避免相近输出直接相减），基准处灵敏度 dV/dR4=−Vs R3/(R3+R4)²，线性近似 ΔV≈灵敏度·dR；表展示有符号线性误差。默认5V/四臂100Ω，右下+1%→101Ω，基准0，输出−.0124378V；线性−.0125V。大幅度变化线性不准确，直接展示误差而非宣称某固定可用小信号范围。
输入Vs0–30V，基准R各.1–1e6Ω，变化−50%…+100%，保证实际右下电阻正。平衡按钮在所需R4超出范围时拒绝。仅理想源、无负载电压表、电阻分压，未考虑噪声、温漂、容差、非欧姆元件、放大器、真实硬件连接、电源、电流极限或器件安全设计。
## V0–V3
V0六条测试先红后绿（平衡、精确输出、灵敏度、零源、非法）；V1四电阻连接、节点电压、变化滑块；V2精确和线性曲线、平衡配置及残差；V3真Chrome基准/平衡/变化/零供电/空值和1440/320。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。真实双宽截图及日志 evidence，待独立复核。

v0.1.1：自动平衡 R1=3,R2=7.9,R3=7 时浮点表示的 R4=18.433333333333334 导致基准输出约1e−16V，旧标签误判。现仅判断 |R2R3−R1R4| ≤4ε max(|R2R3|,|R1R4|)（双精度相对舍入容差），不将实际输出或灵敏度强制舍入为零；R4偏移1e−10Ω仍判为非零。零供电不据输出判定平衡。新增旧版红→新版绿模型测试、真实Chrome验证该边界和明显非零，7/7并重做1440/320证据。
同版修复：允许输入任意精度范围内的小数；滑块 step=any 与数字域同步，避免 0.03% 在滑块被显示为0%。新增实际旧版红、新版绿浏览器断言 evidence/slider-red.txt。
