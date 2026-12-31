# P807 分块均衡实验
需求：不均匀照明下局部增强的公开CV教学。P647 是全局均衡/百分位，P791 是目标CDF匹配；本作重点是实际分块直方图裁剪、再分配、块间双线性插值，并保留噪声增强负结果。
- https://www.mathworks.com/help/images/ref/adapthisteq.html — CLAHE 分块变换、双线性插值。
- https://www.mathworks.com/help/visionhdl/ug/contrast-adaptive-histogram-equalization.html — 裁剪再分配算法实践。
- https://docs.opencv.org/4.9.0/d5/daf/tutorial_py_histogram_equalization.html — 公共教程，全局均衡/CLAHE与噪声折衷。
48×48 3种合成场，固定噪声幅值0/5/15，2×2或4×4等尺寸块，裁剪倍率2/4/8，共54。每块直方图256级，计数 cap=ceil(factor×像素数/256)，裁剪超额后对低于cap桶逐轮均匀加1，剩余按eligible等间距中点分配；严格守恒且不超cap（明确是自定义严格上限方案，非OpenCV逐位复现）。全局和局部使用255×累积比例；局部在相邻块中心双线性确实插值，外侧钳制到边块，使用整数权重在最后半入取整。初始浮点插值曾出现51个半整点舍入差异，保留日志，改用精确整数分数后参考逐像素相同。
比较源输入、全局、局部平均、标准差、已知图案标签相异横竖邻对边差、同算法处理有噪/无噪输入输出RMSE（噪声响应，非去噪误差/视觉质量）。原始图、无噪/有噪两算法输出、每块原始及再分配直方图/LUT、全部指标 gzip 无损。V0 缺核心真实红测；V1 质量和54组合；V2 独立直接直方图和整数中心权重参考逐像素；V3 真双宽 Chromium 全部配置及导出。
复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。

有限观察：36个有噪配置中，全局与CLAHE的噪声响应RMSE均高于原输入36/36，CLAHE低于全局20/36。恒灰噪声5、4×4分块、倍率4时，原输入噪声响应2.890，全局136.440、CLAHE15.415；渐变照明棋纹同款参数时原图图案边差16.126，全局27.726、CLAHE64.207，而CLAHE噪声响应17.735高于全局4.932。局部边差增强与噪声响应恶化可同时出现，因此不宣称某算法普遍更优。
