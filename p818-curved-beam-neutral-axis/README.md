# 理想曲梁：中性轴偏移与直梁近似

矩形曲梁的非线性弯曲应力、平衡和直梁比较。

双击 index.html，无联网依赖。

## 原理与范围
矩形截面高 h、宽 b，rₙ=h/ln(rₒ/rᵢ)，r_c=(rᵢ+rₒ)/2，e=r_c−rₙ。定义内侧拉应力为正，σθ=M/(Ae)(rₙ/r−1)，直梁 σθ≈M(r_c−r)/I；输出以 M/(bh²) 归一。

线弹性，小变形、曲梁纯弯矩、平面截面条件，无轴力和外部结构设计判断。矩形截面高与宽归一，输出纯应力形状；实物承载材料、几何、疲劳不在模型范围。图沿径向截面0内–1外，同量比较归一应力。

## 需求依据
Mississippi State 曲梁教材说明中性轴偏离质心和双曲应力；Washington 曲梁矩形课业列为具体教学例子。

## 参考
- [MS State curved beam theory](https://www.ae.msstate.edu/tupas/SA2/chA13.11_text.html)
- [Washington curved beam rectangular](https://courses.washington.edu/mengr354/jenkins/homework/hmwk3a.pdf)
- [Illinois curved flexural analysis](https://www.ideals.illinois.edu/items/49295/bitstreams/143762/data.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
