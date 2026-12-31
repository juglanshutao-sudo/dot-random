# 自由高斯波包：解析色散与 FFT

一维自由薛定谔波包在有限周期域的谱法与解析密度。

双击 index.html，无联网依赖。

## 原理与范围
无量纲 ℏ=m=1。ψ(x,0)∝exp(−x²/(4σ²))，无限域概率密度为 Gaussian，σ(t)=σ√(1+[t/(2σ²)]²)。谱法每个 k 模乘 exp(−ik²t/2) 后逆 FFT。

数学物理自由粒子，零平均动量，实初始波包。网格 −L≤x＜L 周期边界，初始离散质量归一化；解析是无限域、未按有限窗口重新归一。有限域均方根相对固定 x=0（不是全空间的标准差）；若波包跨周期边界回绕，差距会增大。图横轴 x，密度同尺度，端点周期复制仅绘图。

## 需求依据
Drexel、MIT 和 Rice 的计算量子课程公开讲义用 Gaussian 波包说明色散与谱法，有限域误差独立实验具有教学价值。

## 参考
- [Drexel Wave Packet Evolution](https://physics.drexel.edu/~steve/Courses/Comp_Phys/Physics-325/wavepacket_evolution.pdf)
- [MIT Gaussian Wavepackets](https://ocw.mit.edu/courses/5-73-quantum-mechanics-i-fall-2018/07fc366daeceebfe354b253389065dd7_MIT5_73F18_Lec4.pdf)
- [Rice Free Particle width](https://qonticlab.rice.edu/notebooks/free-packet-2d/index.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 数值实验结论
运行 python oracle.py（独立 NumPy FFT）。σ=0.5/1/2、t=0/1/3/6、L=5/10/16、N=64/128/256，共108组。JS FFT 与 NumPy 密度最大节点差约 5.55×10⁻¹⁶。与无限域解析密度的采样 L1 差最大值随这些有限样本的 L=5/10/16 分别约 0.5150、0.2714、0.03803；说明离散概率守恒无法证明无限域模型近似准确。跨边界周期回绕、初始截断和采样均可能造成差距；该结果不是全域误差上界。
