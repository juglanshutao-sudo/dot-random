# P68 分段扭转图解
双击 index.html，完全离线。左端固定、从左向右串联分段圆轴，各段右端可施加有正负号的外力矩。纯教学，不用于实际机械安全设计。

## 核实参照及需求
- [Engineering LibreTexts: Chapter 6 Torsion](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/06%3A_Torsion)：教科书明确给出分段恒定T/G/J时总角的求和，以及内扭矩和转角要求。
- [Roylance: Shear and Torsion](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_of_Materials_%28Roylance%29/02%3A_Simple_Tensile_and_Shear_Structures/2.03%3A_Shear_and_Torsion)：圆轴扭转公式与公开习题要求求扭转角、空心截面。
- [Engineering LibreTexts: Twisting moments and torsional stiffness](https://eng.libretexts.org/Bookshelves/Materials_Science/TLP_Library_I/07%3A_Bending_and_Torsion_of_Beams/7.06%3A_Section_6-)：扭矩、圆轴扭转刚度相关定义。

## 模型与验证
固定端在左，+x向右，力矩向量沿+x为正（右手定则）。第i段右端节点施加 T_i，正值不代表所有截面同向；本工具内扭矩定义为右侧外力矩的和，右侧切体左端实际内力方向与之相反。固定端反力矩=−ΣT_i，段内扭矩 T_int_i=Σ(j≥i)T_j。圆截面极惯性矩 Jp=π(D⁴−d⁴)/32；分解差分为 (D−d)(D+d)(D²+d²) 降低相消误差。每段Δφ=T_int·L/(G·Jp)，Nm→Nmm、GPa→N/mm²，结果rad，转成°供读图。累计角由左端0逐段增减。内扭矩是分段常量，角沿段线性。轴长和直径独立缩放，所以图不能直接量几何尺寸。

手算反例：两等长等直径等G段的节点外力矩 +20 和 −10 Nm，内扭矩分别 +10、−10 Nm；最终角为0但内部非零，支座反力矩−10 Nm。单段 L=500,D=20,d=0,G=80,T=10，Jp≈15707.963 mm⁴，Δφ≈.00397887 rad（.228°），反力矩−10 Nm。空心同外径刚度更低。测试验证同材同截面分割不改变结果。

范围1–8段，各段 L 1–5000mm，D 1–500mm，0≤d≤D−.1mm，G .1–300GPa，T ±10000Nm。只计算线弹性圆轴静态扭转角模型；不验证小变形条件是否实际满足、材料强度、疲劳、应力集中、空心薄壁失稳、连接细节、径向载荷及现实机械设计安全性。

## 实际迭代
V0 6项测试先失败再实现累计右侧扭矩、极惯性矩和角。V1 绘制轴、力矩方向、扭矩图及累计角。V2 逐段手算数据及三例题、支座平衡残差。V3 改动失效、无效孔径及空值、增删段、实际Chromium file://和390px。
`node build.cjs`，`node --test test.cjs`（6/6），`CHROME_BIN=/path/to/chromium python browser_test.py`。原始日志及桌面移动截图 evidence。待独立复核。

v0.1.1：严格判断名义直径差0.1mm时，比较式用 D−d≥0.1−4ε·max(D,d,0.1)，其中 ε 为双精度机器epsilon；容差只吸收浮点表示误差（在本项目范围内不超过4.45e−13mm），不改变实际教学尺寸或极惯性矩公式。增加 D=2.3,d=2.2 合法及2.21、2.20000000001非法的模型回归，旧版失败→新版7/7通过；实际浏览器也验证2.2通过和2.21拒绝，双屏截图重跑。
