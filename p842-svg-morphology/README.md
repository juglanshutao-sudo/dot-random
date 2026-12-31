# SVG形态学滤镜像素标定台 P842 v0.1.0

SVG轮廓加粗或侵蚀用于图标、描边效果；P135是普通几何morph、P794/P826色值变换，本项验证浏览器原生形态学滤镜的像素几何，不实现通用图像算法。

dilate 扩展，erode 侵蚀；各轴半径在本整数 SVG 用户坐标下等于像素。仅实色矩形、透明背景、整数半径、无其他滤镜；实测原始 RGBA 全像素区域，验证时移除棋盘。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/radius
- https://www.w3.org/TR/filter-effects-1/#feMorphologyElement

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：SVG 图形扩张/侵蚀与原生滤镜](https://stackoverflow.com/questions/12684398/dilate-and-erode-svg-shapes-using-javascript)。明确滤镜改变像素而非生成新路径。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 40 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
透明截图按像素中心独立预测 dilate/erode 的矩形边界、颜色与 alpha，实际全 RGBA 逐点一致（RGB最大2阶、alpha最大1阶），包括侵蚀半径22导致整个矩形消失。UI源不透明度为 fill-opacity（在滤镜前生效），不是整个元素的后滤复合 opacity。
