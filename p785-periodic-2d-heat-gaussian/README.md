# 二维周期热扩散：高斯核与 FFT

各向异性初始高斯热量场在二维周期域的谱法和无限平面解析对照。

双击 index.html，无联网依赖。

## 原理与范围
∂ₜu=αΔu。初始单位总热量 Gaussian 的无限面宽度 σx(t)=√(σx²+2αt)，σy(t)=√(σy²+2αt)。有限周期域双轴 FFT：ûₖₓ,ₖᵧ(t)=ûₖₓ,ₖᵧ(0)e^(−αt(kx²+ky²))。

均质各向同性扩散，初始椭圆 Gaussian，归一化有限周期正方形初始离散热量为1；无限面解析未归一到有限方域。两种解非完全同一边界条件，扩散到边界时差距会增大。频谱有限采样可能出现极小负值；不夹断。图显示 y=0 中央剖面，热图比较完整二维场。

## 需求依据
Stanford 的热方程讲义及 Purdue 谱方法教材解释周期热扩散，Georgia Tech 高斯热核推导支持二维乘积分解。

## 参考
- [Stanford Heat Equation](https://web.stanford.edu/class/math220b/handouts/heateqn.pdf)
- [Purdue Spectral Methods](https://www.math.purdue.edu/~shen7/sp_intro12/book.pdf)
- [Georgia Tech Heat Kernel](https://harrell.math.gatech.edu/pde/ch20wr.html)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 独立二维谱法实验（有限网格）
运行 python oracle.py（NumPy fft2 / ifft2）以54组参数对照完整二维网格。网页逐轴复 FFT 与 NumPy 2D FFT 结果最大节点差约 5.55×10⁻¹⁶；各有限周期域总热量保持为1。与无限平面解析 Gaussian 的采样 L1 误差最大值随半宽 L=4、8、12 分别约 0.6351、0.1723、0.02255（在本有限实验中）；周期边界造成误差，守恒并不证明无限域近似准确。不作全域误差保证。
