# 理想滑动楔：静摩擦平衡区间

归一化水平楔与竖向导向块的摩擦边界、自锁和方向。

双击 index.html，无联网依赖。

## 原理与范围
楔面向右升高，外力 P 左向为正。块所受法向 N与切向 f（沿斜面向上为正）；N/W=cosα+(P/W)sinα，f/W=sinα−(P/W)cosα。静摩擦 |f|≤μN 给 Pmin/W=tan(α−φ) 与 Pmax/W=tan(α+φ)，φ=atan μ。

纯归一化二维静力课堂模型，楔底与垂直导向无摩擦，忽略楔重，不计算真实机械设计、安全或运动后的加速度。Pmin≤0≤Pmax 即零外力可平衡（临界包含）；若所需 N≤0 则假设力系不成立，f/N 未定义。曲线横轴 μ=0–0.8，显示两力界限，零线自锁条件。

## 需求依据
Purdue 工程静力章节明确要求判断楔自锁；UNL 的楔专题强调改变即将运动方向时摩擦力改变方向。

## 参考
- [Purdue Wedges](https://www.purdue.edu/freeform/statics/wp-content/uploads/sites/13/2018/10/LectureNotes_Period_20-min.pdf)
- [UNL Wedges and Screws](https://emweb.unl.edu/negahban/em223/note16/note16.htm)
- [UF Statics wedge free-body](https://web.mae.ufl.edu/uhk/STATICS.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
