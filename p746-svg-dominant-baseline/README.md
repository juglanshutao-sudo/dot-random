# SVG字体基线定位台 P746 v0.1.0

SVG 图表文字垂直定位中把 y 当作盒顶部导致误排；P730 测水平方向锚点、P586 测长度，此项专门测基线。

红线是设定 y 坐标，蓝框是原生 getBBox（字体几何盒并非逐像素墨迹）。移动 y 时框同步移动；不同基线的位移由浏览器和字体度量决定。只研究固定大小、普通横排单文本元素。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/dominant-baseline
- https://www.w3.org/TR/SVG2/text.html#DominantBaselineProperty
- https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement/getBBox

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：SVG 圆内文字的垂直定位](https://stackoverflow.com/questions/29760693/how-do-i-perfectly-center-a-single-character-inside-an-svg-circle)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 40 条实际记录，8 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
