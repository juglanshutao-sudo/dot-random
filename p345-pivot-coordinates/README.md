# P345 旋转原点标尺
固定100×60 CSS盒，严格固定 translate rotate scale 顺序；强调百分比原点、外置原点、包裹矩阵的四个坐标及包围盒真实DOM marker核对，与通用变换顺序工具不同。无3D、嵌套、skew或其他transform-box。
## 需求与核实参照
- [CSS Transforms](https://www.w3.org/TR/css-transforms/)：规范原点平移和矩阵次序。
- [MDN transform-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-origin)：常见CSS旋转原点需求。
- [MDN getBoundingClientRect](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)：真实客户端边界盒。
## V0–V3
V0红测，V1解析模型与角点，V2原点图和原生测量，V3实际外置原点/非均匀比例/旋转双宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
