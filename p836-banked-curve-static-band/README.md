# 倾斜圆弯道：质点静摩擦区间

理想质点的法向力、坡面摩擦方向与无量纲速度边界。

双击 index.html，无联网依赖。

## 原理与范围
令 z=v²/(rg)。N/(mg)=cosθ+z sinθ，f/(mg)=sinθ−z cosθ（向外上坡为正）。静摩擦条件 |f|≤μN ⇒ zmin=max[0,(sinθ−μcosθ)/(cosθ+μsinθ)]；zmax=(sinθ+μcosθ)/(cosθ−μsinθ)，分母≤0 则无有限上限；分母在16倍机器精度量级的浮点零视为数学临界。

纯无量纲圆周质点模型，固定圆周半径、均匀斜面、只考虑重力和静摩擦，忽略滚动、侧倾、空气或真实路况；不是车辆或道路速度建议。理论无有限上限只说明此简化模型不产生上界，不对应现实可任意加速。图横轴归一速度，纵轴 f/N，橙线为静摩擦正负上限。

## 需求依据
UCSB 与 UT Austin 课堂题明确低速摩擦上坡、高速摩擦下坡；UCF 向心力教材提供基础质点条件。

## 参考
- [UCSB banked curve limits](https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/16.36.html)
- [UT Austin ideal banked curve](https://farside.ph.utexas.edu/teaching/301/lectures/node92.html)
- [UCF centripetal force](https://pressbooks.online.ucf.edu/phy2053bc/chapter/centripetal-force/)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
