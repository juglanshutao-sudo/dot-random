# P775 保边滤波台
需求：计算机视觉学习者比较去噪与保边；P695 比较高斯与三箱逼近、P727 比较尺度归一化二阶响应，本题是非线性域+值域权重与普通平滑比较。
- https://users.cs.duke.edu/~tomasi/papers/tomasi/tomasiIccv98.pdf#page=1 — Tomasi/Manduchi 原始双边滤波论文。
- https://docs.opencv.org/4.13.0/d4/d13/tutorial_py_filtering.html — OpenCV 公开教学，普通高斯与双边对比。
- https://itk.org/ITKSoftwareGuide/html/Book2/ITKSoftwareGuide-Book2ch2.html — 工程软件公开教学，域和值域参数。
33×33合成台阶、矩形、三像素宽条纹，固定种子775均匀噪声±0/0.05/0.15并裁到[0,1]；空间σ=1/2，灰度σᵣ=.04/.12/.35，共54组合。窗半径ceil(3σ)、裁剪边界，两个滤波器逐像素归一化同一空间权重，双边额外乘 exp(−(I_j−I_i)²/(2σᵣ²))。全场RMSE、真值3×3（裁剪边界）邻域常值区RMSE，真值不同的横竖相邻像素对输出绝对差平均作为边差（噪声也可增大，不当作单独质量指标），中间行剖面。真实无噪、有噪、两输出、所有指标原始 JSON gzip 无损；不代表真实图像总体表现。
V0 模型缺失实际红测；V1 常值、无限大灰度σ趋近高斯、无噪台阶以及全54组有限性；V2 NumPy直接裁剪窗独立核对均值及边差/平坦区指标；V3 双尺寸真 Chromium 全部场与导出。
复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。

有限观察：54组中双边全场RMSE低于普通高斯50组、高于4组。台阶噪声幅值0.15、空间σ=2时，高斯全场RMSE=0.05944、边差=0.09985（真值0.5）；双边灰度σ=.04 时 RMSE=0.07738、边差0.50865，说明小灰度窗可保留噪声；σ=.12 时 RMSE=0.03857、边差0.50092；σ=.35 时 RMSE=0.03186、边差0.31139，保边和去噪并非同一指标。仅这些合成场。
