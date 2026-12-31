# 并联 RLC：导纳抵消与谐振

理想并联 RLC 阻抗幅相特征、半功率根与 Q。

双击 index.html，无联网依赖。

## 原理与范围
Y=1/R+j(ωC−1/ωL)，Z=1/Y；ω₀=1/√LC，Q=R√(C/L)。|Z|/R=1/√[1+Q²(x−1/x)²]，x=ω/ω₀。−3dB 阻抗根 x±=(√(4+Q⁻²)±Q⁻¹)/2。

纯数学的三元件理想并联、正弦稳态，无串联损耗、电源设计或实际选型。半功率说明限定恒定 RMS 电流源；阻抗相角是电压相对电流，图以频率比 0.1–10 对数横坐标，纵轴 |Z|/R 与 argZ/90°。

## 需求依据
OU 的 AC 阻抗课程明确列出并联 RLC 导纳及 Q；HMC 课程指出并联电路应从导纳入手。

## 参考
- [OU 交流并联 RLC](https://www.nhn.ou.edu/~bumm/ELAB/Lect_Notes/AC_impedance_v2_1_1.html)
- [HMC 并联 RLC 课程](https://pages.hmc.edu/mspencer/e157/fa24/slides/06.pdf)
- [Georgia State 并联谐振](https://hyperphysics.phy-astr.gsu.edu/hbase/electric/parres.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
