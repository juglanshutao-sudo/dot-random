# 同种理想气体：绝热刚性容器平衡

两室温度、密度不同但同种气体，撤隔板后总能量和熵变。

双击 index.html，无联网依赖。

## 原理与范围
总量1 mol，T_f=xT₁+(1−x)T₂，P_f=RT_f/V。ΔS=R(Cv/R)[x ln(T_f/T₁)+(1−x)ln(T_f/T₂)]+R[x ln(x/v)+(1−x)ln((1−x)/(1−v))]。

同一种理想气体、相同常 Cv，绝热刚性总容积、撤去隔板无外功，初末平衡；不涉及真实容器承压或安全。相同气体不应添加异种混合熵，使用每摩尔体积计算热力学熵。图横轴初始一室容积分数0.1–0.9，纵轴总熵及固定的热平衡熵项 J/K。

## 需求依据
MIT 的理想气体熵公式使用温度及比容；Washington 讲义解释理想气体内能只随温度，UVA 说明隔板撤除和熵的状态量。

## 参考
- [MIT ideal gas entropy](https://web.mit.edu/16.unified/OldFiles/www/SPRING/thermodynamics/notes/node39.html)
- [Washington energy and first law](https://faculty.washington.edu/jcv2/CHEM452_WI2023/html/energy_and_the_first_law.html)
- [Virginia entropy & irreversible equilibrium](https://galileo.phys.virginia.edu/classes/152.mf1i.spring02/Entropy.htm)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
