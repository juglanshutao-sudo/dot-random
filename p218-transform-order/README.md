# P218 矩阵顺序调试台
CSS二维列表translate(px)/rotate(deg)/scale各一次，允许6种排列；列向量规则书写左到右相乘实际右侧先应用；完整原点矩阵T(o)M T(-o)。输入限平移和原点±200、角度±360、缩放±5，允许0和反射。与DOMMatrix解析CSS字符串并组合原点独立对照。共同尺度矩形角点可视化。无任意CSS注入、不支持3D或逆矩阵/百分比。
## 需求与核实参照
- [CSS Transforms 1](https://www.w3.org/TR/css-transforms-1/)：实际列表乘积、transform-origin。
- [Geometry Interfaces DOMMatrix](https://www.w3.org/TR/geometry-1/#dommatrix)：真实浏览器矩阵运算与CSS串解析。
- [MDN transform-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-origin)：真实作者需要改变变换原点及顺序。
## V0–V3
V0先建5组测试失败；V1独立仿射乘法；V2 DOMMatrix对照与图形；V3实际浏览器六种顺序、偏原点、0/负缩放、非法边界与双尺寸。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py，作者自测。
