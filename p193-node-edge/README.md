# 节点边缘实验
两个解析函数 Runge 1/(1+25x²)、exp(x)，区间[-1,1]。重心权按真实浮点节点积求逆并归一化，精确节点直接取值（包含两端），2–32阶比较。不是严格连续最大误差；高阶等距病态与浮点误差不区分。
实验 node experiment.cjs：2函数×8阶×2节点法=32条，64032真实采样值（每组2001）。原始 JSON、CSV。Runge n=20 最大误差59.8223 vs0.017737；n=32约5058.96 vs0.001618。反例：n=4 Runge 等距最大0.43836 小于Cheb 0.45998；RMS则相反。exp n=12 到32等距误差由6.95e−13增至1.35e−9，Cheb在高阶约1e−15；浮点舍入仍影响结果。不泛化所有函数。
公开需求与核实参照：
- BYU ACME Lab 重心插值Runge练习 https://labs.acme.byu.edu/Volume2/PolynomialInterpolation/PolynomialInterpolation.html
- Colorado AM5600 Homework 1，等距和Chebyshev极值节点比较 https://www.colorado.edu/amath/sites/default/files/attached-files/hw_01_1.pdf#page=1
- Stanford Math114 重心权与Runge https://web.stanford.edu/class/math114/decks/interpolation/issues_and_enhancements.html
node test.cjs；node build.cjs；node experiment.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。V0–V3见PLAN，作者验证非独审。
