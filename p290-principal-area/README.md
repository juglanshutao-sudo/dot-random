# 面积惯性主轴谱
截面面积惯性张量[[Ix,−Ixy],[-Ixy,Iy]], Ixy=∫xy dA，坐标逆时针转角，主方向为最大本征值对应第一轴；各向同性时方向任意。矩形输入质心坐标或给定有效张量（正定，主值比≥1e−12数值限制）。用缩放特征值与det/max求小主值，再在主轴框架旋转避免近退化相消；Ix+Iy迹不变。单位mm⁴，不是质量惯量，不用作实际工程安全/承载结论。
公开需求及核实参照：
- Mississippi State VLSM principal area axes，Ixy为零与惯性迹 https://www.ae.msstate.edu/vlsm/shape/area_moments_of_inertia/papmi.htm
- University of Florida Statics Lecture31 product of inertia, principal moments, Mohr circle课程练习 https://web.mae.ufl.edu/uhk/Statics.html
- Virginia Tech geometric properties of areas, principal axis and centroid https://www.setareh.arch.vt.edu/safas/007_fdmtl_13_geometric_properties_of_areas.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
