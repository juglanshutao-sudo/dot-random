# 点质量主惯性轴：质心与转向

三点质量不等时的质心移动、平行轴与转动惯量方向。

双击 index.html，无联网依赖。

## 原理与范围
底部两单位质量固定(−1,0),(1,0)，顶点(m,x,y)。质心按质量加权；Ixx=ΣmΔy²，Iyy=ΣmΔx²，Ixy张量元=−ΣmΔxΔy，二阶实对称矩阵主值。角θ上独立逐点距离平方和 I(θ)=Σm(Δy cosθ−Δx sinθ)²。

无量纲点质量教学模型，不是连续面积惯性，不作实际结构设计。方向以逆时针相对 x轴，角相差180°为同一轴；相对精度约1e−12退化时方向不唯一。图为质心轴转角与质量惯量。

## 需求依据
Caltech质心讲义、Portland State刚体主轴讲义与Northwestern现代机器人课程解释质量分布与转动惯量矩阵，适合点质量直观练习。

## 参考
- [Caltech Feynman lectures](https://www.feynmanlectures.caltech.edu/I_19.html)
- [Portland State rigid bodies](https://web.pdx.edu/~egertonr/ph425/Ph425ch9.htm)
- [Northwestern principal inertia](https://modernrobotics.northwestern.edu/nu-gm-book-resource/8-2-dynamics-of-a-single-rigid-body-part-1-of-2/)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
