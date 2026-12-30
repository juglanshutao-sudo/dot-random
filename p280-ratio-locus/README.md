# 比距之圆
固定 A=(-d/2,0)、B=(d/2,0)，PA/PB=k，d 0.5–10、k 0.2–5。圈心和半径从平方距离展开；k=1是垂直平分线。绘图限定相对窗口，近1的巨大圆自然成为局部近直线，圆参数点可在窗口外。点从内分点用半角公式避免近1时坐标抵消。k=1的点参数另用有限 y=d sin(t)，不声称跨1参数点连续，只轨迹在局部连续。SVG仅导出当前图窗表达。
- [MathWorld Apollonius Circle](https://mathworld.wolfram.com/ApolloniusCircle.html)
- [Kedlaya Geometry Unbound 6.5](https://kskedlaya.org/geometryunbound/gu-060118.pdf#page=63)
- [Underground Mathematics坐标教学需求](https://undergroundmathematics.org/geometry-of-equations/the-circle-of-apollonius-coordinate-edition/solution-1)
V0距离比/互反边界红；V1公式和稳定点参数；V2交互轨迹图与导出；V3真实双宽40输入及标签边界。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
