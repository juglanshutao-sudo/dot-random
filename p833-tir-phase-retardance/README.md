# 全反射：TE/TM 相位与倏逝衰减

只研究全反射区的复反射相位差、界面连续性与临界近似。

双击 index.html，无联网依赖。

## 原理与范围
η=n₂/n₁，θc=asin η，γ=√(sin²θ−η²)。TE 切向 Eᵧ 和 TM 切向 Hᵧ 的 r=(A−iγ)/(A+iγ)，A 分别 cosθ、η²cosθ，|r|=1，φ=−2atan2(γ,A)。倏逝振幅 exp(−γ k₁ z)。

两透明无耗无磁半空间，采用 exp(−iωt) 约定及界面所示切向场，TM 采用 Hᵧ 振幅（与其它电场基底可能有常相位约定差）。只计算 θc 至90°的全反射侧，90°为极限；临界处 γ=0，1/e长度无有限值。近临界 γ≈√[2ηcosθc(θ−θc)]，只适用于微小弧度差。图两相位单位为度，横轴 u。

## 需求依据
UT Austin 光学讲义明确 TE/TM 相位不同及倏逝波；MIT 演示与 Illinois 讲义将全反射相位偏移作为独立知识点。

## 参考
- [UT Austin total internal reflection](https://farside.ph.utexas.edu/teaching/315/Waveshtml/node60.html)
- [MIT Phase shifts](https://learn.mit.edu/video/11546/phase-shifts-in-total-internal-reflection?playlist=11536)
- [Illinois Fresnel phase notes](https://hep.physics.illinois.edu/home/serrede/P436/Lecture_Notes/P436_Lect_06p5.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 独立有限网格与反例
运行 python oracle.py（70位 mpmath 复数线性方程求解），6档 η ×12档临界至掠射角度份额 u，共72项。网页相位与独立界面矩阵最大差约4.99×10⁻¹⁴度；u≤10⁻⁵ 的有限网格 TM 近临界相位最大误差约8.83×10⁻⁵度，但完整有限网格可高达324.04度，说明小角度近似不可延伸至掠射。临界点无有限的倏逝1/e长度；这不是所有折射率、角度或介质的误差界。
