# 理想气体：节流与等熵膨胀

相同压比的两种稳流过程，对比温度、轴功及熵变。

双击 index.html，无联网依赖。

## 原理与范围
绝热节流 h₂=h₁ ⇒ T₂=T₁；定比热理想气体可逆绝热 T₂/T₁=(p₂/p₁)^[(γ−1)/γ]；稳流轴功 cp(T₁−T₂)，Δs=cp ln(T₂/T₁)−R ln(p₂/p₁)。

只比较理想气体、定比热、稳流绝热、忽略宏观动能势能变化；不适用真实流体 Joule–Thomson 冷却、设备性能预测。图横坐标压比 0.1–1，纵轴为 T₂/T₁。

## 需求依据
UT Austin 热学讲义解释实际节流和等焓，Texas A&M 说明理想气体 JT 系数为零；课程常混淆节流与可逆膨胀。

## 参考
- [UT Austin 节流](https://farside.ph.utexas.edu/teaching/sm1/Thermalhtml/node68.html)
- [Texas A&M 理想气体 JT 效应](https://www.chem.tamu.edu/class/majors/chem328/CHEM%20328_Chapter%2002.pdf)
- [Michigan State 等熵关系](https://www.egr.msu.edu/classes/me440/somerton/Propulsion.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
