# P727 尺度斑点实验
需求：视觉尺度空间学习、理解近似 DoG 及尺度归一化 LoG；公开论文和科研教学。P711 是一阶梯度张量角点，P695 是高斯/箱模糊近似，本作是二阶尺度响应。
- https://home.cis.rit.edu/~cnspci/references/dip/feature_extraction/lowe2004.pdf#page=4 — SIFT 原论文说明 DoG/(k−1) 对尺度归一化 LoG 的近似。
- https://link.springer.com/article/10.1007/s10851-012-0378-3 — Lindeberg 尺度选择理论。
- https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.ndimage.gaussian_laplace.html — 高斯二阶导数算子及边界。
方法：33×33 周期图像，中心高斯斑2/3.5 px、台阶、常值，σ=1/1.5/2/2.5/3.5/4，k=1.1/1.6 共48组合。卷积离散截断 ±ceil(4σ)，G 归一化，G'' 减去直流总和乘G，保证常值零响应。LoG=σ²(G''⊗G+G⊗G'')*I，DoG=[G(kσ)*I−G(σ)*I]/(k−1)。共享响应色标，差独立色标；全场 RMSE、最大差值、中心跨尺度曲线。前向近似锚定低尺度σ，不是中间尺度；周期边缘可能产生额外响应。不是 SciPy 默认数值完全兼容，也不是完整 SIFT 或通用质量结论。
V0 缺失核心实际红测；V1 常值、解析高斯斑中心、近倍率比较和全部48组有限性；V2 原始数据 gzip、未压缩 SHA256、SciPy direct 2D 周期卷积独立复核；V3 真 Chromium 双视口全部组合与 JSON 导出。
复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。

独立 SciPy 参考初跑时台阶数组整数类型导致卷积输出被截断；失败证据保留在 v2-initial-reference-red.txt，修正参考输入为 float64 后复核。此改动不是修改 JS 核心。

有限观察：两种高斯斑的 LoG 中心最负响应采样尺度分别为2与3.5；k=1.1 的 DoG 同样，k=1.6 的前向近似则分别偏到1.5和2.5。对应高斯斑全场 RMSE 范围：k=1.1约0.000705–0.005979，k=1.6约0.003542–0.030607；台阶场分别约0.007253–0.012621与0.032112–0.052053。仅限这些离散场、尺度和周期边界，常值误差为浮点舍入，不将其解读为尺度优劣。
