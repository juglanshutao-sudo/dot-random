# P695 同尺度模糊
需求：图像处理学习者将三次均值滤波与高斯配对观察边缘、纹理和脉冲误差。离线本地 index.html，可选图像与尺度并导出 CSV。四个原创解析场（脉冲、台阶、棋盘、周期波）、16/32/64 格、盒半径1–4，共48对。
## 方法
半径r的整数对称均值核方差 r(r+1)/3；三次方差 r(r+1)。采样高斯截断半径 ceil(4√(r(r+1)))；数值二分 σ 使离散核归一化后方差精确配对（不是把连续 σ 当实际方差）。周期边界避免逐轮边缘复制差别。二维均为可分离，盒滤波滑动和，记录代码对应乘加项/加减/除法，非 GPU 或时间比较。显示差×10裁剪，指标未裁剪。
- https://peterkovesi.com/papers/FastGaussianSmoothing.pdf#page=1 — 迭代盒滤波近似与方差。
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.uniform_filter.html — 参考实现与边界。
- https://www.mia.uni-saarland.de/Publications/gwosdek-ssvm11.pdf#page=2 — 高斯卷积截断及近似。
V0 缺核心红测；V1 16组解析方差、DC保持；V2 原数据 gzip、未压缩SHA、独立 SciPy 完整二维高斯核卷积及 uniform_filter 三轮。参考初次对单位脉冲整数数组默认输出整数导致失败，保留证据，改为明确浮点输入后才验收；V3 真实两视口遍历48模式、CSV、尺寸和错误检查。复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。只比较有限合成样本。
