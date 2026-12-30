# P535 单调样条实验 v0.1.0
需求：传感器单调标定/累计数据插值时不希望凭空出现负值或局部逆转；比较自然三次样条与形状保持的 PCHIP。
直接打开 index.html，选择六种原始单调数据集，运行后图示与 CSV 采样同时更新。变更数据即清空旧结果。自然边界二阶导为零；PCHIP 使用加权调和均值和单侧端点导数；只考虑区间内数据。
参考（网页检索核实）：
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.PchipInterpolator.html — PCHIP 定义、端点
- https://docs.scipy.org/doc/scipy/tutorial/interpolate/1D.html — C²与 C¹取舍
- https://epubs.siam.org/doi/abs/10.1137/0905021?journalCode=sijcd4 — Fritsch-Butland 局部算法原文索引
- https://epubs.siam.org/doi/abs/10.1137/0717021 — 单调曲线条件
V0：无核心模块时 node test.cjs 红测（保留）；V1：两种算法实现，节点/平台测试；V2：6个原始数据集（每区间201样点），独立 SciPy CubicSpline natural / PchipInterpolator 逐点核对，最大误差1.89e-15。自然样条明显超调的三组：阶跃0.109239、非均匀陡坡0.795896、下降0.007763；PCHIP全部≤5.56e-17。V3：真实离线 Chromium 双宽度交互，见 evidence/browser.txt、截图。
复现：node test.cjs; node -e 'console.log(JSON.stringify(require("./core").sweep()))' > evidence/raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
限制：是有限采样，不是解析极值证明；无真实连续函数故无误差排名，PCHIP并不总更准确。
