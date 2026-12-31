# P711 角点双镜
需求：CV 学习者理解角点与边缘的区分及参数影响，公开 OpenCV 教程明确展示两算法比较；离线可调场景/角度/噪声/相对阈值。
- https://home.cis.rit.edu/~cnspci/references/dip/feature_extraction/harris1988.pdf#page=1 — Harris 原始论文。
- https://docs.opencv.org/4.13.0/d4/d8c/tutorial_py_shi_tomasi.html — 两响应定义、相对阈值和抑制距离。
- https://www.lix.polytechnique.fr/Labo/Frank.Nielsen/Note-Harris-StephensCornerDetector.pdf#page=1 — 局部张量、窗口、角点响应说明。
## 方法
32×32正方形及无限直边裁剪场，解析旋转0/15/30/45°，每像素4×4子采样；均匀有界独立伪随机噪声幅值0/0.03/0.12，固定种子711。中心差分、5×5均值张量，内部26×26区域（外圈响应存0占位）；Harris det−0.04tr²，Shi–Tomasi λmin。每种响应独立正最大值阈值默认0.1，降序贪心半径3像素抑制，再贪心匹配3.5像素内最近尚未被匹配的解析顶点。直边没有真角点，召回未定义；空检测准确率未定义；不以未知作零。有限24种样本，非 OpenCV 数值兼容性或真实性能结论；原始尺度不可直接比较。
## 数据
evidence/raw.json.gz 是完整24场的数字图像、原始两响应和检测/匹配指标，gzip 无损；raw-sha256.txt 是未压缩 SHA256 与长度；node generate.cjs 重现，python verify.py 用独立 NumPy 张量乘积、det/eigvalsh 核对每场全部内部像素；evidence/metrics.txt 为有限样本结果。node test.cjs 验证常值、轴边、正方形、重现性及有限指标。
复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
有限观察：默认阈值下12个正方形场两方法均匹配4个真角，Harris 的假阳性为0–9，Shi–Tomasi为4–27。在12个直边场中均无真角，Harris 为0–44个假阳性，Shi–Tomasi为0–55。噪声和旋转改变结果；这不是普遍优劣判断，也不是固定绝对响应阈值的比较。

## 可复核阶段
V0：隔离的无核心实现夹具执行当前验收测试，确定会失败（回溯构造，非先前历史日志）；V1：核心模型验收；V2：规则、几何或独立数值验证；V3：真实 Chromium 禁外网，分别1440/320宽度交互、无横溢和脚本异常、截图。各阶段输出见 evidence/。
