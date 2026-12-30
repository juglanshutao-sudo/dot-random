# 灰阶重建试验
双击 index.html，六种原创连续解析场（线性坡、低频乘积正弦、tanh陡阶、高斯亮斑、高频振荡、余弦斜带），5/9/17个均匀节点/边（含端点）。在单位方形每边96个等距像素中心直接解析求真值，重建双线性与 Catmull–Rom（Keys 参数−0.5）分离卷积。域外索引复制端点；原节点仅点采样不做抗混叠；显示灰度裁剪至[0,1]，计算指标使用未裁剪浮点值。
## 研究
18对×9216评估点；独立 NumPy 以 Keys 分段核矩阵乘法（与作者三次 Horner 插值不同）及独立解析函数复核所有指标。MAE 为绝对误差均值；单位范围外点数和局部四角极值范围外点数容差1e−10，最大单位过冲幅度保留所有浮点值。双三次MAE降低9/持平2/增加7（容差1e−12）；6组单位范围越界，10组局部过冲；双线性均无。线性坡面5节点双线性接近精确，双三次因端点复制产生0.003489 MAE。其他反例包括陡阶5和9节点、窄斑5节点与斜带5节点。仅固定连续场和节点/边界口径，不声称照片或任意分布更好。
## 核实参考与需求
- [Robert Keys, Cubic Convolution Interpolation for Digital Image Processing, IEEE 1981](https://ncorr.com/download/publications/keysbicubic.pdf#page=1) 原论文，图像几何变换及分离卷积动机。
- [University of Toronto CSC320 interpolation notes](https://www.cs.toronto.edu/~jepson/csc320/notes/slidesInterp.pdf#page=4) Catmull–Rom、2D线性/三次分离教学。
- [Meijering, IEEE chronology of interpolation](https://bigwww.epfl.ch/publications/meijering0201.pdf#page=10) 图像采样、边界策略和实际分辨率任务。
- [OpenCV Resizing and Rescaling Images](https://opencv.org/blog/resizing-and-rescaling-images-with-opencv/) 实际图像缩放需求；本模型不是 OpenCV INTER_CUBIC 的具体实现。
## V0–V3
V0 输入节点精确、常数、坡面和过冲测试先写无模型失败；V1 真实分离插值模型；V2 18对实验与独立矩阵核复验；V3 实际双宽18场景四图、节点尺寸、坡面、CSV字节及无溢出。复验 node --test test.cjs; node generate.cjs; OPENBLAS_NUM_THREADS=1 python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
