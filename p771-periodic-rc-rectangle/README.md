# RC 周期稳态：占空比与纹波

一阶无源 RC 矩形激励的周期固定点、平均值与峰峰差。

双击 index.html，无联网依赖。

## 原理与范围
v̇=(u−v)/τ；高段 A=e^(−DT/τ)，低段 B=e^(−(1−D)T/τ)，vH=(1−A)/(1−AB)，vL=BvH。周期均值恒为 D（归一高电平1）。

理想一阶 RC，输入高1低0、电压均已归一化、周期稳态而非第一个周期，无真实元件、负载或供电。曲线显示归一时间 0–1 和输入/输出电压。

## 需求依据
Clemson RC 实验教材明确指出方波半周期短时不能完全充放，Michigan 讲义用周期/τ 对比，固定点模型区别于任意初始的单次瞬态。

## 参考
- [Clemson RC 方波实验](https://science.clemson.edu/physics/labs/labs/223/rc/index.html)
- [Michigan RC system identification](https://ctms.engin.umich.edu/CTMS/index.php/Content/Introduction/Control/StateSpace/?aux=Activities_RCcircuitB)
- [SMU 时变 RC 练习](https://www.physics.smu.edu/tneumann/110X_Spring2025/intro/1106/worksheet7/)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
