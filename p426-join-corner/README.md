# 尖角裁切台 P426 v0.1.0
离线打开 index.html。矢量设计的实际问题是尖角stroke溢出边界或突变为bevel，需预判并检查原生stroke。
核实资料：[W3C SVG2 Painting](https://www.w3.org/TR/SVG/painting)、[MDN stroke-linejoin](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-linejoin)、[MDN stroke-miterlimit](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-miterlimit)。
限定两条长度90、对称直线，内角15–165°，有限实数限制1–10，线宽4–30，butt端点，三种join。全miter长度/线宽=1/sin(θ/2)。比值超限制时回退bevel；顶点到尖端为线宽×比值/2、到bevel边为线宽×sin(θ/2)/2。原生isPointInStroke探测二者中点；等阈值浮点边界可能不一致，不声称通用曲线和所有SVG样式。
V0写单测缺模型红，V1公式5单测，V2实际168原生点探针，V3双宽无效输入、UI操作、截图。复测 node build.cjs; node model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py。作者测试并非独评。
