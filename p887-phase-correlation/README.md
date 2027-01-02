# 错位归航（P887，探索研发）
对两个 16×16 人工图案估计整数像素循环位移，比较相位归一化相关和空间直接相关。算法分别使用二维可分离 DFT、共轭乘积/归一化和空间穷举。显示基准、移动、两种峰面以及位移与歧义。输入增益/偏移/噪声；固定种子可复现。
 
## 实际需求 / 来源
- [OpenCV motion analysis 官方文档](https://docs.opencv.org/4.3.0/d7/df3/group__imgproc__motion.html)：phaseCorrelate 用于估计平移及配准，实际 CV 使用场景；本项目采用纯 JS 整数 DFT，并无亚像素估计。
- [scikit-image registration API](https://scikit-image.org/docs/stable/api/skimage.registration.html)：周期位移的同余歧义、phase normalization 的噪声取舍。
- [Guizar-Sicairos, Thurman, Fienup 2008 Optics Letters 原文](https://opg.optica.org/ol/abstract.cfm?URI=ol-33-2-156)：高精度配准算法背景及 Fourier 计算。这里只做整数周期模型展示，并不实现原文的升采样算法。
- [scikit-image 官方配准示例](https://scikit-image.org/docs/stable/auto_examples/registration/plot_register_translation.html)：演示可视化偏移和相关峰需求。
没有用户访谈或真实相机数据。实验模型刻意限制周期边界、正增益、加性均匀噪声；两者去均值。直接相关是未归一化空间相关。相位法有效频率幅值低于相对阈值的系数置0；符号为基准移动至观测的偏移，不是反向对齐位移。多峰或常量面明确不唯一。图像显示时才裁切亮度。实际算子不叫FFT，core.js 中 fft2 函数实现的是直接可分离 DFT，未作FFT性能宣称。

## V0—V3 与实验
先写 test.cjs，执行失败（模块不存在）；V1 实现两方法，对320组已知整数平移和整个原始相关面与直接穷举结果校验，检验纯色、周期棋格。V2 实现四面同步、实时控制和唯一峰报告，模型回归。V3 增加五档噪声×四种图案×32种子独立实验（node experiment.cjs），保存 evidence/noise-sweep.json：数据由本模型真实计算，不泛化为一般配准优劣。浏览器因系统限制未成功启动；已写实际操作脚本，不能宣称截图合格。待独立评审。
