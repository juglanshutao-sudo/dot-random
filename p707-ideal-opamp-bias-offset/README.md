# 理想运放：输入偏置与电阻补偿

反相理想运放的双输入偏置电流、误差以及匹配条件。

双击 index.html，无联网依赖。

## 原理与范围
Vout = −(Rf/R₁)Vin + Rf I₋ − (1+Rf/R₁)Rb I₊。匹配 Rb = R₁∥Rf 时偏置为 Rf(I₋−I₊)。

电流定义为流入运放。kΩ × μA = mV。仅数学模型：虚短、无饱和、无供电限制或器件选型；偏置差不一定抵消。

## 需求依据
Analog Devices 教程专门讨论输入偏置导致的输出误差与电阻补偿，课堂 KCL 检验可以直接定位符号错误。

## 参考
- [ADI MT-038](https://www.analog.com/media/en/training-seminars/tutorials/mt-038.pdf)
- [ADI 精密放大器偏置](https://www.analog.com/en/resources/technical-articles/2022/07/16/10/28/minimize-voltage-offsets-in-precision-amplifiers.html)
- [ADI AN-937](https://www.analog.com/en/resources/app-notes/an-937.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
