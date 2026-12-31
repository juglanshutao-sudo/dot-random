# 同心球形电容：电势与场能

同心球壳间的高斯定律、场能体积分与电容。

双击 index.html，无联网依赖。

## 原理与范围
C=4πεab/(b−a)，E(r)=Q/(4πεr²)，V(r)=Q/(4πε)(1/r−1/b)，U=½QV(a)=∫½εE²·4πr²dr。

内外同心理想导体表面存放 +Q、−Q，均质线性介质，外球电势为零。r=a,b 处读取介质一侧；内外导体内部电场为零。q=0 时下图为单位非零电荷归一化形状，不做 0/0。曲线横轴 0–1 对应 (r−a)/(b−a)。

## 需求依据
UCF 与 Ohio State 教材明确用球对称 Gauss 法推导电容，场能的独立积分提供校验。

## 参考
- [UCF 球形电容](https://pressbooks.online.ucf.edu/osuniversityphysics2/chapter/capacitors-and-capacitance/)
- [Ohio State 电容与能量](https://ximera.osu.edu/electromagnetics/electromagnetics/electrostatics/digInCapacitance)
- [UNLV 电容课堂讲义](https://www.physics.unlv.edu/~jeffery/course/c_phyi/phyi_lec_2012/026_cap.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
