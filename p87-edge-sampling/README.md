# 斜边显微镜 P87
双击 index.html。比较中心、4×4、8×8，精确像素面积作为基准；另用64×64扫描线中心采样独立高分辨交叉验证。原创凸几何，无素材。
## 实验
32×32，16个固定种子21–36×旋转矩形/三角形共32组。每组1/4/8规则子像素格点中心采样、精确逐像素矩形裁切后鞋带面积、64×64高分辨独立扫描线取交点后统计子像素中心。后者不调用前者的点在多边形测试。记录全图MAE、边缘MAE、误差面积（总覆盖面积差绝对值）及交叉MAE。假设三种逐级改进，记录有无反例。不评价GPU耗时、纹理/光照/Gamma、主观视觉，不保证总体推断；测试固定种子，仅凸多边形。
## 核实参考与需求
- [Microsoft Rasterization Rules](https://learn.microsoft.com/en-us/windows/win32/direct3d11/d3d10-graphics-programming-guide-rasterizer-stage-rules)：实际工程的多采样可见性与边缘混叠。
- [Khronos OpenGL Multisample](https://wikis.khronos.org/opengl/Multisample)：覆盖采样与存储/性能代价。
- [Sub-pixel Anti-Aliasing via Triangle-Based Geometry Reconstruction](https://onlinelibrary.wiley.com/doi/full/10.1111/cgf.12476)：研究动机是边缘覆盖；本实验只研究几何覆盖而非重实现论文。
## 迭代
V0 核心、面积守恒及独立扫描线测试 evidence/v0-test.txt。V1 四块像素显微对照。V2 固定实验 JSON、反例按钮、CSV；V3 Chromium 导出 CSV 全值与Node原始数据一致、空与零种子、双屏实测。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。
