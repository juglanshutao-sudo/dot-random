# 简支梁移动载荷：固定截面影响线

单位移动点载荷的支座反力、固定截面剪力跃变与弯矩。

双击 index.html，无联网依赖。

## 原理与范围
单位移动载荷 P，归一 x∈[0,1]。RA/P=1−x，RB/P=x，Mc/(PL)=c(1−x)−max(c−x,0)，Vc/P=−x（载荷在截面左），=1−x（载荷在截面右）。

理想简单支承、仅静力移动载荷位置参数，无动力冲击、挠曲、材料与结构安全。剪力在 x=c 时有左右极限，不给唯一值；弯矩连续。图横轴是载荷位置而非沿梁内力剖面，固定截面不变；两线各用明确无量纲归一。

## 需求依据
Purdue、Colorado 与 Berkeley 结构力学教材将移动单位力、固定位置剪力和弯矩的影响线单独讲解，与固定载荷内力图不同。

## 参考
- [Purdue Influence Lines](https://engineering.purdue.edu/~aprakas/CE474/CE474-Ch3-ForceMethod.pdf)
- [Colorado moment influence line](https://civil.colorado.edu/~saouma/files/Saouma-Structural-Analysis-Lecture-Notes.pdf)
- [Berkeley structural engineering reader](https://www.ocf.berkeley.edu/~chiep/wp-content/uploads/2024/01/CE-120-Structural-Engineering-Reader.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
