# 直边菲涅耳衍射：数值积分收敛

归一化半平面衍射强度、复振幅积分与几何光学对照。

双击 index.html，无联网依赖。

## 原理与范围
C(u)=∫₀ᵘ cos(πt²/2)dt；S(u)=∫₀ᵘ sin(πt²/2)dt；I/I₀ = [(1/2+C)²+(1/2+S)²]/2。

标量近轴 Fresnel 模型，半无限直边，光由 u>0 侧直达，u<0 为几何阴影；u=0 恰好四分之一强度，而几何光学突变处未定义。粗网格可能严重欠采样，双数值法一致不等于精确。曲线均为 I/I₀。

## 需求依据
UW 光学实验明确研究半平面衍射及近远场区别；对振荡积分比较步长，是可靠学习需求。

## 参考
- [UT Austin 直边衍射公式](https://farside.ph.utexas.edu/teaching/315/Waveshtml/node102.html)
- [UW 一维衍射实验](https://courses.washington.edu/phys331/1d_diffraction/1d_diffraction.php)
- [University of Denver 光学干涉衍射](https://mysite.du.edu/~etuttle/optics/ywave.htm)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 真实数值探索
运行 `python oracle.py`（独立 SciPy special.fresnel）复现 19 个归一化位置 × 7 档区间数 = 133 组采样。N=16、32 时 Simpson 最大绝对强度误差分别约 2.389、0.1864，而中点法约 0.8561、0.04029；粗振荡求积时高阶法并不总更准。N=128、1024 时 Simpson 最大误差分别约 1.938×10⁻⁴、4.276×10⁻⁸；中点法约 1.779×10⁻³、2.727×10⁻⁵。曲线与两法差仅供学习，独立基准 CSV 中保存实测精度；以上是有限网格，不声称全域保证。几何光学只在几何阴影/亮区取 0/1，边界不定义。
