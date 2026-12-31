# P776 帕斯卡共线
需求：射影几何教学中的圆锥曲线六边形对边交点共线；P728 是三边垂足共线而本题是六点弦的交点，P744 是椭圆仿射切线而非射影三点。
- https://encyclopediaofmath.org/wiki/Pascal_theorem — 定理及射影推广。
- https://math.ucr.edu/~res/progeom/pgnotes07.pdf#page=27 — 高校射影几何讲义。
- https://users.math.uoc.gr/~pamfilos/eGallery/problems/Pascal.html — 高校交互几何示例、相对边定义。
椭圆 a,b∈[0.2,5]；六点参数角度支持任意顺序（含自交）。齐次叉积生成边、对边交点，取最稳定的交点对叉积求直线，单位坐标算点线残差及行列式。|w|<1e−10作为无穷远近似，线的前两分量范数<1e−10判无穷远线；重复/过近、重合或极病态拒绝。不处理重复点切线极限，也不覆盖其他圆锥曲线类型；有限点过远可不绘但表格明确显示坐标。
V0 模型缺失实际红测；V1 一般、单组平行、全平行无穷远、重复点/半轴退化；V2 1000组随机六点有理圆 BigInt精确齐次行列式为零，并计算对应仿射椭圆残差；V3 双尺寸真Chromium。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。

V3 图形复核改进：凸六边形的交点常很远；默认和单组平行预设改为明确允许的自交顶点顺序，使帕斯卡线与有限交点在合理范围内可见；保留任意角度输入和图外坐标。数学模型不变，重新完成双尺寸验证。
