# P679 系数预算实验室
需求：信号处理学习者观察同一预算下两个正交基的局部和全局表达差异，不下载图片、编码器或模型。离线打开 index.html；选择场、分辨率、预算，实时比较并导出 CSV。
## 方法
DCT-II 双向正交归一化；Haar 使用完整一维 dyadic 正交基的张量积（不是标准逐层二维 LL-only 分解，也不是整数 Haar）。保留绝对值最大的 k 个系数，完全同值以行主序索引决定；近浮点平局可能有不同选择。MAE/MSE/PSNR 在未裁剪重建上计算，显示裁剪至 0–1。能量包含均值/DC。实验 3 个尺寸、4 个解析合成场、5 个预算、2 个变换共120个结果，非实际图片压缩，无量化、编码、字节、主观质量结论。
## 参照
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.fft.dctn.html — 多维 DCT 与 ortho。
- https://docs.scipy.org/doc/scipy/tutorial/fft.html — 正交 DCT-II/逆变换依据。
- https://scikit-image.org/docs/stable/api/skimage.metrics.html — PSNR 测量及数据范围。
## V0–V3
V0 测试优先，缺失核心红测；V1 24 次完整/部分重建和 Parseval；V2 generate.cjs 生成原始 JSON，gzip 保真，verify.py 独立 SciPy DCT 与 Kronecker 构造 Haar 正交基复算，120 实验最大系数/重建绝对差 3.11e-14。V3 两尺寸离线真实浏览器，遍历12种尺寸与场组合及完整/部分预算、下载 CSV、响应式边界；日志和截图在 evidence。复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
