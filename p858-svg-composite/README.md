# SVG双源合成像素标定台 P858 v0.1.0

SVG双源重叠区域的 Porter-Duff 与 arithmetic 混合不同，P842形态学/P826通道映射/P794矩阵不同。本项目固定两色区域验证预乘 alpha 合成。

两个输入由原生 feFlood 固定矩形与颜色生成，不涉及外部图像；sRGB、预乘 alpha 公式独立预测四区核心 RGBA。透明截图移除棋盘后验证，固定示例不推广任意异质颜色或全部 Porter-Duff 算子。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite
- https://www.w3.org/TR/filter-effects-1/#feCompositeElement
- https://www.w3.org/TR/compositing-1/#porterduffcompositingoperators

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：SVG滤镜实现 exclusion 与 arithmetic/预乘 alpha](https://stackoverflow.com/questions/43991821/svg-filter-simulate-blending-mode?noredirect=1)及[SVG形状 XOR 排除](https://stackoverflow.com/questions/53002103/how-to-exclude-shapes-in-svg-or-canvas)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
独立 Python 对预乘红/蓝和 alpha 应用 Porter-Duff 因子或 arithmetic 固定线性系数，再转 straight RGBA。实际四采样点与完整 230×120×24=662400 像素全部逐项验证（最大3色阶容差），不假设其他图形、k1/k4 或 blend mode。

|operator|alpha|A独有|交叠|B独有|外部|
|---|---|---|---|---|---|
|over|1|[255, 0, 0, 255]|[255, 0, 0, 255]|[0, 0, 255, 255]|[0, 0, 0, 0]|
|over|0.5|[255, 0, 0, 128]|[170, 0, 85, 192]|[0, 0, 255, 128]|[0, 0, 0, 0]|
|in|1|[0, 0, 0, 0]|[255, 0, 0, 255]|[0, 0, 0, 0]|[0, 0, 0, 0]|
|in|0.5|[0, 0, 0, 0]|[255, 0, 0, 64]|[0, 0, 0, 0]|[0, 0, 0, 0]|
|out|1|[255, 0, 0, 255]|[0, 0, 0, 0]|[0, 0, 0, 0]|[0, 0, 0, 0]|
|out|0.5|[255, 0, 0, 128]|[255, 0, 0, 64]|[0, 0, 0, 0]|[0, 0, 0, 0]|
|atop|1|[0, 0, 0, 0]|[255, 0, 0, 255]|[0, 0, 255, 255]|[0, 0, 0, 0]|
|atop|0.5|[0, 0, 0, 0]|[128, 0, 128, 128]|[0, 0, 255, 128]|[0, 0, 0, 0]|
|xor|1|[255, 0, 0, 255]|[0, 0, 0, 0]|[0, 0, 255, 255]|[0, 0, 0, 0]|
|xor|0.5|[255, 0, 0, 128]|[129, 0, 129, 127]|[0, 0, 255, 128]|[0, 0, 0, 0]|
|arithmetic|1|[255, 0, 0, 128]|[128, 0, 128, 255]|[0, 0, 255, 128]|[0, 0, 0, 0]|
|arithmetic|0.5|[255, 0, 0, 64]|[128, 0, 128, 128]|[0, 0, 255, 64]|[0, 0, 0, 0]|

