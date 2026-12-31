# 刚体冲量：支座冲量零点

平面理想刚体绕固定轴的角冲量与支座冲量。

双击 index.html，无联网依赖。

## 原理与范围
I_O=m(a²+k_G²)。横向冲量 J 作用在距固定支点 b 处，I_O Δω=Jb；质心线冲量 maΔω=J+R ⇒ R/J=(b/a)/(1+κ²)−1，κ=k_G/a。

纯抽象二维刚体、初始静止、固定理想铰、冲量时间无限短、输入横向冲量非零，重力瞬间冲量忽略。支座零点 b*/a=1+κ² 可能不在实际刚体上，本工具不设计任何实物或撞击应用。图沿 b/a=0–4 比较 R/J 与质心线冲量/J。

## 需求依据
MIT 工程动力学教学明确列出 center of percussion 问题，UCSB 的科学演示均强调支座冲量在特定作用点消失。

## 参考
- [MIT 工程动力学题](https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/center-of-percussion-problem/)
- [MIT 冲量与复摆理论](https://ocw.mit.edu/courses/16-07-dynamics-fall-2009/c0c881f96f4ff4e21f082c88e8b015d6_MIT16_07F09_Lec24.pdf)
- [UCSB 支点零冲量教学](https://www.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/28.38.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
