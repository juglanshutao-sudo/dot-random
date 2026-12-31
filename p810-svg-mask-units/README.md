# SVG遮罩区域坐标标定尺 P810 v0.1.0

SVG 遮罩区域会随目标尺寸改变或保持用户坐标；P587 测遮罩亮度/alpha转换，本项固定 alpha 模式与单一白遮罩图形，仅测 maskUnits 区域坐标。

遮罩内容坐标始终 userSpaceOnUse，白图形覆盖整个 SVG。区域与目标取交集后才显示颜色；透明棋盘用于正常 UI，验证时移除背景并直接读取 RGBA 的 alpha。纯整数边界，不测试渐变/滤镜/抗锯齿边缘。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/maskUnits
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask
- https://www.w3.org/TR/css-masking-1/#MaskElement

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：maskUnits 与 maskContentUnits 如何影响遮罩位置](https://stackoverflow.com/questions/52685648/how-do-maskunits-maskcontentunits-attributes-affect-mask-positioning)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 32 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
测试临时清除棋盘和页面背景、SVG固定视口左上，保留完整 RGBA 截图中 alpha 通道的所有230×120像素，各像素中心按独立几何交集核验。PNG SHA 和全 alpha 原始记录保留。
