# 视线图册 P104
双击 index.html。透视投影（非等距），相机偏航/俯仰、眼高、距离、焦距与盒子宽高。主图三世界轴消失点，地平线与延长线，隐藏线可切换；眼高不改变水平地平线，俯仰改变。俯视图仅显示水平位置偏航。单个轴对齐盒，有限安全视点范围；消失点画外输出坐标，无穷远标记。无摄影图、三维通用裁剪/光照、镜头畸变或任意场景。
## 核实参照
- [University of Utah Mathematics of Perspective Drawing](https://www.math.utah.edu/~treiberg/Perspect/Perspect.htm)：视点坐标与投影关系。
- [CMU single view modeling](https://graphics.cs.cmu.edu/courses/15-463/2007_fall/Lectures/SingleView.pdf)：方向无穷远的消失点。
- [Berkeley CS184 Perspective](https://msdnaa.eecs.berkeley.edu/~cs184/fa09/lectures/08-Perspective.pdf)：课程教学对地平线/消失点的需求。
## 迭代
V0 相机正交基、中心投影、退化/方向共线与面可见性的Node测试；V1 单盒SVG与地平线；V2 三方向/观察视点滑块和顶视视线；V3 实浏览一点/两点/三方向、眼高不改变地平线、藏线切换、参数边界、窄屏和双截图。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。

V0.1.1 作者复查：偏航改为相机绕盒子前面中心等距环绕，同时改变朝向，这样两方向模式真实露出侧面，不只是原位转头。顶视图缩尺保证相机极限距离可见。新增可见侧面实浏览断言，重新测试。
