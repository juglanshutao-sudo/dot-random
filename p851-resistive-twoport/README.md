# 电阻双端口：Z/Y 与互易

用正电阻 T 网络和等价 Π 网络验证两端口映射。

双击 index.html，无联网依赖。

## 原理与范围
Z=[[a+c,c],[c,b+c]]；detZ=ab+ac+bc，Y=Z⁻¹。Π 电导分别 b/d、a/d、c/d。单位圆端口电压 (cosθ,sinθ) 上功率 VᵀYV = g₁V₁²+g₂V₂²+g₃(V₁−V₂)²。

纯无量纲正电阻抽象网络，无外部独立或受控源；I均流入端口，共同参考电位。互易不意味着端口完全对称。图示两个独立功率计算方法，曲线应重合；不用于实际硬件。

## 需求依据
HMC双端口讲义、Ole Miss课堂T网络例题和Utah课程目标要求掌握Z与Y互逆、开路/短路参数及互易性。

## 参考
- [HMC two-port networks](https://pages.hmc.edu/ruye/e84/lectures/ch2/node4.html)
- [Ole Miss T network example](https://www.phy.olemiss.edu/~cremaldi/PHYS321/chapter-1.pdf)
- [Utah impedance/admittance matrices](https://my.ece.utah.edu/~cfurse/ece5320/lecture/L8/L8.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
