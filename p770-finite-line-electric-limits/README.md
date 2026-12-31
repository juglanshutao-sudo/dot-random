# 均匀有限线电荷：近场与远场

中垂线精确电势与电场、点电荷及无限线近似。

双击 index.html，无联网依赖。

## 原理与范围
取半线长 a=1，电势以 kλ 归一，电场以 kλ/a 归一。V=2asinh(1/ρ)，E=2/[ρ√(1+ρ²)]。点电荷总量2λa 给 E点=2/ρ²，无限线近似 E线=2/ρ。

只考虑正均匀线电荷的中垂线上一点，有限线电势取无穷远零；无限线电势不能沿用此基准，故只作电场近似。图横轴 ρ=0.1–100 对数，纵轴 E精确/E线 及 E精确/E点，两个接近1的区间分别表示对应近似较佳。

## 需求依据
Oregon State 与 UCF 的电势课本明确讨论有限线积分和无限线参考差异；USNA 研究教材推导有限线的电场。

## 参考
- [Oregon State 有限线电势](https://books.physics.oregonstate.edu/GSF/vlinefinite.html)
- [UCF 连续电荷电势](https://pressbooks.online.ucf.edu/osuniversityphysics2/chapter/calculations-of-electric-potential/)
- [USNA Rod Electric Field](https://www.usna.edu/Users/physics/mungan/_files/documents/Scholarship/RodElectricField.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
