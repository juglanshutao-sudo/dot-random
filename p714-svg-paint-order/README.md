# SVG绘制顺序叠色尺 P714 v0.1.0

图标文字描边盖住内部色彩时需要调绘制顺序；其他SVG工具测试滤镜或几何而非实际颜料叠色。

正常绘制先填充再描边；改成先描边再填充，内部半描边被不透明填充覆盖。本项目的像素矩阵在 Chromium 中直接采样、仅对固定矩形与不透明颜色有效，实际边缘抗锯齿区域未测。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/paint-order
- https://developer.mozilla.org/en-US/docs/Web/CSS/paint-order
- https://www.w3.org/TR/SVG2/painting.html#PaintOrderProperty

V0：错误基线断言见 browser_test.py 的 negative 阶段（旧假设预期失败）。V1：原生控件/DOM/SVG 实现。V2：执行实际 Chromium 测试及取样。V3：中文离线界面，1440/320截图、窄屏无横向整页溢出及独立可复核断言。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：SVG 外描边与内半描边遮盖](https://stackoverflow.com/questions/76931249/specifying-the-stroke-alignment-for-an-svg-circle)（动机，规范和实测为技术依据）。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际测试记录，8 条旧假设失败证据。原始 JSON gzip 与 SHA256 见 evidence。
