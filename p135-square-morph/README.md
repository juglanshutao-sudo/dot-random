# 方核显微实验 P135
双击 index.html。二值掩膜（32×24），平坦奇数正方形结构元直接二维与横竖两次一维，腐蚀AND及膨胀OR。两阶段边界都为用户选定常量0或1，无短路，所有邻域合并计数。常量 padding 行的水平运算仍为该常量，因此同二维无限扩展。OR/AND 结合律与正方形核的笛卡尔积给出严格等价，不推广到任意核。
## 固定实验
种子41–48、三图样、3/5/9、两运算、两边界=288组，逐像素比较，真实计数及前景量见 JSON/CSV。计数是每一次读值及合并的次数，不是CPU操作或耗时，不涉及滑窗/向量化/内存性能、非矩形、灰度。
## 核实参照和需求
- [scikit-image footprint decompositions](https://scikit-image.org/docs/stable/auto_examples/numpy_operations/plot_footprint_decompositions.html)：实际大核可分离性能需求，15×15案例。
- [scikit-image morphology API](https://scikit-image.org/docs/stable/api/skimage.morphology.html)：边界与分解。
- [scikit-image Morphological Filtering tutorial](https://scikit-image.org/docs/stable/auto_examples/applications/plot_morphology.html)：掩膜邻域最小最大。
## 迭代
V0 二维/一维与已知角点、常量边界、对偶性及全部实验Node测试；V1 四图并排；V2 实验计数、可选边界/运算、JSON/CSV；V3 Chromium实操边界、腐蚀、导出CSV所有行逐值复核、空零种子、双宽离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
