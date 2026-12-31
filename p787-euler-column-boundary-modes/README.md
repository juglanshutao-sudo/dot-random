# Euler 理想柱：端约束特征值

四种端边界条件的最低无量纲屈曲特征值与模式形状。

双击 index.html，无联网依赖。

## 原理与范围
Euler 线弹性小挠度柱，α²=Pcr L²/EI。铰铰 α=π，固自由 π/2，固固 2π，固铰最小非零根 tanα=α（π<α<3π/2）。K=π/α。模态形状按网格峰值归一。

理想直柱、理想端约束、线性小挠度分岔、仅无量纲特征值比较，不考虑材料屈服、缺陷、偏心或真实承载力，不可作为结构设计。图横轴 x/L 0–1，两线为所选模态/铰铰参考模态。

## 需求依据
Purdue 与 Stanford 的材料力学讲义将欧拉载荷及端约束列作独立课堂知识；固铰特征根不是精确 K=0.7，应以方程检验。

## 参考
- [Purdue Euler buckling](https://purdue.edu/freeform/me323/wp-content/uploads/sites/2/2019/12/Lecture42_annotated.pdf)
- [Stanford ideal end supports](https://web.stanford.edu/class/me111/handouts/lecture_13)
- [KhAI fixed-pinned mode](https://demenko.khai.edu/wp-content/uploads/2021/01/25-Buckling-of-Columns-Part-1-1.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
