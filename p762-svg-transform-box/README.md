# SVG变换参考框标定尺 P762 v0.1.0

SVG 图标围绕错误中心旋转常由 transform-box 不同造成；P218 测变换顺序，本项固定旋转并测真实参考框与 CTM。

灰虚线表示原矩形；蓝点是按参考框算出的旋转中心；红色由原生 transform 绘制。真实 getCTM 与独立平移-旋转公式比较，固定 240×150 ViewBox 与单一矩形，不概括嵌套变换。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/transform-box
- https://developer.mozilla.org/en-US/docs/Web/CSS/transform-origin
- https://drafts.csswg.org/css-transforms/#transform-box

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：SVG矩形如何绕自身中心旋转](https://stackoverflow.com/questions/15138801/rotate-rectangle-around-its-own-center-in-svg)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
view-box 原点旋转时红矩形可能越出 SVG 视口，图形按视口裁剪；CTM 和变换后角点读数仍完整。
