# 带限反相微分：双极点数学响应

无量纲双极点传递函数对照理想微分器。

双击 index.html，无联网依赖。

## 原理与范围
H(jx)=−jGx/[(1+jx)(1+jλx)]，理想微分 H₀=−jGx；相位展开 −90°−atan x−atan(λx)。数学幅值峰 x=1/√λ。

理想运放虚短、串联输入 RC 和并联反馈 RC 的抽象传递函数，x=ωτ₁、λ=τ₂/τ₁、G 为无量纲系数。仅课堂频响，不提供实际元件选择、稳定性、带宽、供电、搭建或调试。图为两幅值 dB 的对数横轴。

## 需求依据
UCSD 的课堂文档指出理想微分高频幅值无限长大，Michigan 的两 RC 反馈拓扑及 SIU 理想微分讲义提供数学对照需求。

## 参考
- [UCSD ideal differentiator response](https://neurophysics.ucsd.edu/courses/physics_120/op_amp_differentiator_ckt.pdf)
- [Michigan differential topology application note](https://eecs.umich.edu/courses/eecs311/f09/handouts/national_an31.pdf)
- [SIU ideal frequency lecture](https://www.engr.siu.edu/staff/spezia/eet304b/Lectures/Lecture16.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
