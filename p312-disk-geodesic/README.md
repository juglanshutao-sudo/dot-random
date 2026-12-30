# 圆盘最短径
单位Poincaré圆盘，百分之一整数坐标，严格圆内且两点不同。整数叉积精确判断过原点的直径。其余由线性方程 2c·p=1+|p|²、2c·q=1+|q|² 得圆心，R²=|c|²−1，正交圆。绘图并非直接用巨大圆心计算：用Möbius z↦(z−P)/(1−conj(P)z) 将P移原点，直径采样后逆变换得到稳定内弧；距离2 atanh ρ。SVG折线近似，模型正交几何与独立acosh距离实验证。
- [MathWorld Poincaré disk](https://mathworld.wolfram.com/PoincareHyperbolicDisk.html)
- [Uppsala课程测地线练习](https://www2.math.uu.se/~thomase/diff01pb3latex/diff01pb3latex.html)
- [UFABC公开几何教学需求](https://matematizou.gradmat.ufabc.edu.br/en/2024/05/17/poincare-disk-and-hyperbolic-geometry/)
V0红；V1精确直径判定/圆公式与逆变换；V2交互图；V3双宽7距离、边界和SVG导出。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
