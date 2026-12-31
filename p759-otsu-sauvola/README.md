# P759 明暗分割
需求：视觉/OCR 教学需要非均匀光照下的二值化比较；P743 是边缘追踪，不做面积前景分割，P727 为尺度响应。
- https://doi.org/10.1109/TSMC.1979.4310076 — Otsu 原论文，灰度类间方差判据。
- https://www.sciencedirect.com/science/article/pii/S0031320399000552 — Sauvola 与 Pietikäinen 原始自适应二值化论文及真实文档降质场景。
- https://scikit-image.org/docs/stable/auto_examples/segmentation/plot_niblack_sauvola.html — 公开图像分割教程，对照全局与局部方法。
48×48 合成灰阶图，细字形笔画/大块前景，背景220线性下降0/80/140，前景减70，确定性均匀噪声±0/12/28，四舍五入灰度。局部窗9/15/25，k=.2，R=128，共54组合；Otsu 以类间方差最大的最小阈值判深色前景 I≤T（常值图无有效划分，返回值−1），Sauvola s 为总体标准差，边缘窗裁剪、不填充；积分图加速均值及平方均值。原始图、真值、全局及局部掩码、阈值图、混淆矩阵和指标均可导出。查准/召回/F1/IoU 只有分母非零才定义；有限合成场，非真实文档/OCR评价。
V0 缺核心实际红测；V1 常值、两峰阈值、窗口与混淆矩阵测试、54场；V2 原始gzip无损数据与直接局部窗、精确有理数Otsu独立复核；V3 真实浏览器两宽度全部选项与导出。
复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。

有限观察：54组中 Sauvola 的 IoU 高于 Otsu 33组、低于15组、相同6组；细笔画27组有18组较高、4组较低，大块前景27组则15组较高、11组较低。在明暗差140、噪声12、窗15时，细笔画 IoU 从0.398到0.994，大块从0.486到0.871；无明显不均光时局部窗亦可漏掉大片内部。仅针对上述有限模型参数及窗口，不将其概括成普遍优劣。
