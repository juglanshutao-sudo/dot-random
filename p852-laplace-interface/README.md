# 水滴与肥皂泡：两层界面

区分压力跳跃与表面自由能的倍数。

双击 index.html，无联网依赖。

## 原理与范围
单球面 Δp=2γ/R，U=4πR²γ；理想等半径双层薄膜 Δp=4γ/R，U=8πR²γ。力平衡和固定 γ 的 dU/dV 给出相同压差。

两球形界面，均匀 γ，薄膜厚度远小于 R，不考虑重力、蒸发、材料变化或实际破裂。单个气泡浸液只有一条界面，不等于空气中的肥皂薄膜。图均为归一压差。

## 需求依据
Harvard 双泡演示区分单、双界面，UT Austin和Utah表面张力讲义用半球力平衡及能量推导解释倍数。

## 参考
- [Harvard double bubble](https://sciencedemonstrations.fas.harvard.edu/presentations/double-bubble)
- [UT Austin spherical interfaces](https://farside.ph.utexas.edu/teaching/336L/Fluid/node42.html)
- [Utah surface tension and energy](https://www.eng.utah.edu/~lzang/images/lecture-8.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
