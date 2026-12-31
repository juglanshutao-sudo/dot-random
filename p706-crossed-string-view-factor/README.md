# 平行辐射条带：交叉线视角因子

无限长、有限宽平行条带视角因子与面积求积验证。

双击 index.html，无联网依赖。

## 原理与范围
F₁₂ = (|AD|+|BC|−|AC|−|BD|)/(2W₁)，亦等于 ∬ H²/[2(H²+(x−y)²)^(3/2)] dx dy / W₁。

上下条带无限延伸于图外方向；A/B 是下边端点，C/D 是上边端点。漫射、无阻挡、平行。双重中点求积每维 200 格，不适用于任意有限面。

## 需求依据
Waterloo 热传递课堂讲义明确教授 Hottel 交叉线，工程计算可用独立求积交叉检验。

## 参考
- [Waterloo Hottel 方法](https://www.mhtlab.uwaterloo.ca/courses/ece309/lectures/notes/S16_chap7_web.pdf)
- [IGNOU 辐射形状因子](https://egyankosh.ac.in/bitstream/123456789/92219/1/Block-4.pdf)
- [TU Wien 交叉线推导与数值应用](https://www.iue.tuwien.ac.at/phd/manstetten/Approximation-Flux-in-High-Aspect-Ratio-Structures.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
