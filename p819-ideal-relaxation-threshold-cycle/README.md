# 理想松弛振荡：阈值与驻留时间

自治双阈状态反馈 RC 的充放电周期和非对称占空比。

双击 index.html，无联网依赖。

## 原理与范围
归一理想两状态输出 u=1 或0。电容一阶状态 dv/dt=(u−v)/τ，达到高阈值从高切低，低阈值从低切高。tH/τ=ln((1−L)/(1−H))，tL/τ=ln(H/L)，T=tH+tL。

自治周期状态与 RC 指数响应数学模型，阈值为抽象独立参数；无器件实现、启动电路、工作电压/频率选型、器件噪声、延迟。周期相位等于1返回初始高状态，达到高阈值瞬间切低。图显示同归一电压的两状态与电容。

## 需求依据
Illinois 松弛振荡课堂资料明确从两个阈值推导充放电时间；Lawrence 与 Wayne 课程对 RC 指数周期进行讲解。

## 参考
- [Illinois relaxation lecture](https://courses.grainger.illinois.edu/ece110/fa2019/content/labs/Modules/TheRelaxationOscillator_v2.pdf)
- [Lawrence oscillator notes](https://www2.lawrence.edu/fast/STONEKIM/COURSES/Oscillators_notes.pdf)
- [Wayne oscillator lecture](https://neuron.eng.wayne.edu/auth/ece3300/ECE330_8.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

v0.1.1：统一公开 series[1] 最后一采样与 phase=1 的周期返回约定（返回高状态）；旧 v0.1.0 的 entry SHA 为 7ffa13beef453afbeb92521f7d8be84aa57512e43be9e51eb73e5436e886ae5e。保留独立评审提出的问题和新增红绿测试记录。
