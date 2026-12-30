# 双频织线
双击 index.html，纯几何无音频。正整数频率1–12Hz、相位±180°、非零振幅比0.2–2。x=sin(2πfₓt)、y=Bsin(2πfᵧt+φ)；最短参数共同周期T=1/gcd(fₓ,fᵧ)秒，整周期内各完成f/g次。重复经过同一点或同一线段不代表参数函数已返回同一相位。XY同尺度图与时间序列共享游标，闭合残差精确由双精度原始端点计算，SVG曲线用960段采样。理想几何，不作实际仪器测量结论。
## 核实参考及需求
- [UW-Madison Wonders of Physics Lissajous](https://wp.physics.wisc.edu/ingersollmuseum/exhibits/waves/lissajous/) 整数比例闭合与真实教学演示需求。
- [MathWorld Lissajous Curve](https://mathworld.wolfram.com/LissajousCurve.html) 参数化与非零幅值周期条件。
- [Wolfgang Erb University of Padua Lissajous Curves](https://www.math.unipd.it/~erb/Lissajous.html) 整数频率与相位图。
- [University of Iowa Lissajous figures](https://instructional-resources.physics.uiowa.edu/3a8020-lissajous-figures-oscilloscope) 教学频率比与相位几何需求。
## V0–V3
V0 先写周期、同频退化和非法参数，模块缺失红灯；V1 参数化模型；V2 576组频率/相位、每组17时间位置平移周期、独立除数枚举及同频直线/圆；V3 双宽真实预设、游标0/100/37%、无效清除及最大频比和SVG边界。
复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
