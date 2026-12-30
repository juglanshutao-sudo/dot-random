# RLC 谐振台 · P51
双击 index.html，输入 R(Ω)、L(mH)、C(μF)、正弦源 RMS 电压和频率。三条元件输出分别 H_R/H_L/H_C（相对源电压），显示对数频率增益、相角、半功率区、工作点和电压相量、耗散/无功/视在功率；可到 f₀/f₁/f₂、开关曲线、导出完整扫频。图为理想串联模型，不评估实际耐压、零件选型、电气安全。

## 3个核实参照及公开需求
1. [OpenStax University Physics: RLC series circuits with AC](https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits-with-ac)：阻抗、各元件电压相位、交流阻抗教学真题。
2. [Fiore Series Resonance](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/AC_Electrical_Circuit_Analysis%3A_A_Practical_Approach_%28Fiore%29/08%3A_Resonance/8.2%3A_Series_Resonance)：半功率频率、带宽、Q 与各元件电压。
3. [MIT OCW 2.003 Lab 5](https://ocw.mit.edu/courses/2-003-modeling-dynamics-and-control-i-spring-2005/pages/labs/lab_5/)：实际课程实验测量 LRC 频率响应函数、阻尼变化影响；这里仅模型教学非硬件复现。

## 模型
Z=R+jX，X=ωL−1/(ωC)；H_R=R/Z，H_L=jωL/Z，H_C=−j/(ωC Z)；I_rms=V_s/|Z|。输出相角以源为0°，电流为−atan2(X,R)；相量图则以电流为0°绘制三个实际元件电压首尾相加。P=I²R，Qvar=I²X，S=V_s I，功率因数=R/|Z|（零源时仍报告网络相位的极限定义）。理想交流驱动电流在 f₀=1/(2π√LC) 峰值，半功率满足 X=±R；ω₁=2/[C(√(R²+4L/C)+R)]，ω₂=(√(R²+4L/C)+R)/(2L)，Δf=R/(2πL)；Q=√(L/C)/R。f₁表达避免消减误差。自由阻尼 ζ=(R/2)√(C/L)；欠阻尼自由频率 f_d=f₀√(1−ζ²)，临界为0、过阻尼不振荡（|ζ−1|<1e−12 按临界近似）。电流峰不等于 L/C 各自峰或自由阻尼频率；R、L、C 输出实际幅值可能很高，不用于现实额定判定。
扫频自适应包含 f₀、f₁/f₂、当前频率，220等比分割并在半功率频带100等差加密。极窄带宽在总览可小于像素；准确值参考表格与导出点。R .01–1e5 Ω、L .001–10000mH、C .001–1e6μF、V 0–1000V、f 1e−15–1e20Hz 为数学限界，不能视为实际使用温度/电压/频率范围。零源 transfer 与相角仍定义，实际相量和功率全零。
默认 R=10Ω,L=10mH,C=100μF,V=10V：f₀=159.154943Hz、I(f₀)=1A、VR=10V、VL=VC=10V、φ=0°。两半功率处 |H_R|=1/√2，P=Pmax/2。

## V0–V3
V0先写7组模型测试，缺模块红灯，再实现复阻抗计算、谐振和半功率、零源、阻尼分类及输入验证。
V1离线内嵌曲线、可选择输出端口并切换f0/f1/f2，报告电流相角和各输出。
V2补齐窄峰采样、逐项电压相量与功率审计、CSV。
V3实际 Chromium 验证谐振、两个半功率边界、输出开关、导出、零源、空值/陈旧清理、高Q、390px和离线；截图实看。作者自测不等同独评。
运行 `node build.cjs`，`node --test test.cjs`，`CHROME_BIN=/path/to/chromium python browser_test.py`。
