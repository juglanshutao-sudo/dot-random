# 球面大圆
单位球，以经纬度生成两向量，叉积给平面法向，atan2(|p×q|,p·q)取较短中心角；平面正交单位基逐点生成完整大圆与较短弧。旋转视向经纬度，正交投影，z<0背面虚线。整度输入，叉积小于1e−12拒绝重合/对跖（浮点退化阈值）。正对按钮视向取最接近整度，不声称精确对齐。弦长与球面弧长比较，非真实导航。
- [UCI球面几何教学](https://www.math.uci.edu/~vmm/Surface/sphere/sphere.html)
- [Zagreb Descriptive Geometry球面截平面](https://www.grad.hr/geomteh3d/Plohe/plohe7_eng.html)
- [Via Technology球面向量几何](https://via-technology.aero/navigation/spherical-vector-geometry/)
V0红；V1单位向量/平面/距离与独立haversine；V2正交投影和视向；V3双宽六距离和真实SVG导出/退化。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
