# 平面导流：无量纲动量收支

理想稳流控制体的入口、出口与反力方向。

双击 index.html，无联网依赖。

## 原理与范围
F面/ṁV₁ = eₓ − κ(cosθ eₓ+sinθ eᵧ)。F流体=−F面；合力大小 = √(1+κ²−2κcosθ)。

纯课堂控制体，入口沿 +x，出口转角逆时针为正，稳流单入单出、等质量流率、周围同压、忽略重力和其它力，无量纲。速度损失由 κ 表示，本模型不求真实设备运动、尺寸或材料。图线路为受流体作用的面的 Fx、Fy 同尺度。

## 需求依据
UT Austin 流体力学公开实验使用动量方程解释偏转的力分量；理解反力符号常比单独算大小更重要。

## 参考
- [UT Austin 动量方程讲义](https://caee.webhost.utexas.edu/prof/kinnas/319LAB/slides_s23/momentum_a.pdf)
- [UT Austin 动量实验说明](https://caee.webhost.utexas.edu/prof/kinnas/319LAB/Lab/Lab%205-Momentum%20Pinciple/5-Momentum.htm)
- [Portland State 动量收支实验](https://web.cecs.pdx.edu/~derekt/Classes/ME%20320%20Winter%202022/Laboratory/Exercises/Jet%20impact.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
