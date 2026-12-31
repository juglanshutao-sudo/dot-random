# 温变导热：Kirchhoff 变换与离散通量

一维稳态非线性导热解析变换和调和平均离散求解。

双击 index.html，无联网依赖。

## 原理与范围
无量纲 θ(0)=0、θ(1)=1，k(θ)=1+βθ>0。d(kθ′)/dx=0；Kirchhoff U=θ+βθ²/2=(1+β/2)x，稳定逆式 θ=2U/(1+√(1+2βU))。离散每段通量 F=k调和·Δθ/Δx，固定点迭代。

稳态一维、均匀截面、无热源、温度范围仅 θ∈[0,1]。通量显示大小，热流真实方向与温度梯度相反。调和平均离散法与解析变换独立，非线性迭代收敛后比较节点误差；观察点使用线性插值。图横轴 x/L，纵轴 θ。

## 需求依据
温度依赖导热论文直接用 Kirchhoff 变换处理一维稳态热流；BYU 有限体积讲义说明调和平均系数的教学与数值需求。

## 参考
- [Temperature dependent conductivity 1D Kirchhoff](https://journals.sagepub.com/doi/10.1177/109719639602000107)
- [UFPR exact Kirchhoff conduction](https://revistas.ufpr.br/reterm/article/view/70798)
- [BYU finite volume harmonic conductivity](https://ignite.byu.edu/cbe541/lectures/fv2/)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 有限网格实验与反例
运行 python oracle.py（SciPy 非线性 root，以通量差为残差直接求解整个节点系统，非网页阻尼 Picard）。β∈{−0.8,−0.4,0,0.5,2,3}、N∈{4,8,16,32,64} 和两个观察位置：30个独立系统、60条核验。两离散实现最大节点差约1.98×10⁻¹³；与连续解析的有限网格最大节点差 N=4/8/16/32/64 依次约0.05552/0.02142/0.006022/0.001502/0.0003753。β=3时位置 x/L=0.5 的精确温度约0.6385，若误用常导热线性剖面会报0.5；β=−0.8 则约0.3486。β=0退化为线性解，故直线并非普适稳态解。上述有限采样不提供全域误差上界。
