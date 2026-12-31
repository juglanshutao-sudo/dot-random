# 双平行灰体辐射交换

无限平行两灰表面：热阻网络、辐射度与净热流。

双击 index.html，无联网依赖。

## 原理与范围
Q/A = σ(T₁⁴−T₂⁴)/(1/ε₁+1/ε₂−1)。独立解 J₁=ε₁σT₁⁴+(1−ε₁)J₂，J₂=ε₂σT₂⁴+(1−ε₂)J₁。

两无限平行、不透明、漫射灰面，视角因子 F=1，周围无其他交换，真空；仅建模，不含对流导热。温度必须是 K，净热流可为负。

## 需求依据
Lienhard 热传递教材专门用无限平行灰面推导辐射度热阻，学生需要理解多次反射及方向。

## 参考
- [Lienhard 热传递教材](https://people.brandeis.edu/~kuntawu/advanced_physics_laboratory/thermal_Lienhard.pdf)
- [Waterloo 辐射交换课堂讲义](https://www.mhtlab.uwaterloo.ca/courses/ece309/lectures/notes/S16_chap7_web.pdf)
- [IGNOU 辐射热传递教材](https://egyankosh.ac.in/bitstream/123456789/92219/1/Block-4.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
