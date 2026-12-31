# P744 中点椭圆
需求：三角形几何与仿射教学，识别 Steiner 内切椭圆与圆区别。P712 内外切圆由等距三边求得，本作是仿射椭圆且切点须在中点；P433 椭圆周长与本题也不同。
- https://mathworld.wolfram.com/SteinerInellipse.html — 中点切线、重心。
- https://www.cut-the-knot.org/triangle/SteinerInellipse.shtml — 重心坐标与切线方程。
- https://www.cut-the-knot.org/Curriculum/Geometry/GeoGebra/TriangleThreeCirclesEllipse.shtml — 仿射等边三角形证明及教学演示。
参考等边边长1，内切圆半径 √3/6；映射 U=B−A、V=(C−A−U/2)/(√3/2)，M=(√3/6)[U V]。椭圆 G+M(cos t,sin t)，SVG精确仿射圆；半轴为奇异值、焦点由主轴方向确定，面积=π|det M|，面积比π/(3√3)。中点用 M⁻¹ 变回单位圆校验，切线方向平行边；独立支撑函数验证。
V0 无核心实际红测；V1 半轴/中点/面积关系与退化；V2 一千随机三角形独立支持函数和半平面检查；V3 双尺寸真实 Chromium。坐标±100且相对叉积≤1e−8×最长边²时拒绝数值病态；不声称无限精度。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
