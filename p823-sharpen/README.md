# 锐化的副作用
可交互有限合成图像实验，不是自然图像效果排名。5×5二项式核 [1,4,6,4,1] 外积/256；USM = input + a(input−blur)，Laplacian = input + a(input−四邻均值)，边界复制。轴方向 Nyquist 同增益1+a，但其他频率不同。54组 3 图×3噪声×2种子×3增益，未剪裁数据，真值 MSE 与平坦误差、越界像素。平场噪声反例，锐化可恶化误差。无噪声平场无改变。实验不是泛化优劣。
实际需求：[University of Michigan 图像锐化互动教材](https://ip.eecs.umich.edu/js/Image_processing-master/img_procg/sharpen/sharpen.html) 明确比较两种方法；[scikit-image unsharp](https://scikit-image.org/docs/stable/auto_examples/filters/plot_unsharp_mask.html) 公式及实际调参；[OpenCV Laplace kernel](https://docs.opencv.org/doc/doxygen/html/da/d85/tutorial_js_gradients.html) 与 [OpenCV sharpen](https://docs.opencv.org/4.3.0/d2/dbd/tutorial_distance_transform.html) 浮点深度/溢出说明。V0 缺核心；V1 DC/冲激响应；V2 独立 SciPy 卷积及指标，原数组 gzip 无损、明文哈希；V3 离线交互下载。node generate.cjs; python verify.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
54 cases, max abs error 0 sharpen worsens MSE 65 improves 31
V2 首次独立 SciPy 校验出现整数 dtype 截断，应卷积 float64 真值；修正验证器后逐像素误差为零，原始数据未变。54组每组两次锐化，65恶化、31改善、12持平。

### v0.1.1 审核修复
A评审发现导出数据缺种子；实际浏览器复现 seed=88 导出抛出 KeyError（见 evidence/v011-seed-red.txt）。修复仅增加所选原始 seed 字段，非 LCG 内部状态，双尺寸导出断言 seed=88 通过。原始数组和统计不变。
旧 entry SHA256: d0945223778af0f1d5b6dd34a5db5ed7572ac6ab74c6a8e5520d99f0dcd2311c
新 entry SHA256: 2b5b479c8d01c29dca4e78b7ea5de3621a8ffe96e3d474814bdfebe00f149617
