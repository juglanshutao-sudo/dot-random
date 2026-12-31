# 上下标字形原生实验室 P827 v0.1.0

数学或化学文本常把上下标简单缩放平移，但字体可带真正专用 glyph。与 P731 合成字体、P811 连字不同。原始 IBM Plex Sans regular OFL 字体包含 subs/sups 数字映射；本实验仅样本数字。

实际 GSUB 专用上下标字形与 hmtx 宽度、字形轮廓以及原生 CDP/像素对照。保持基础字号、关闭 kerning；仅这款字体、Chromium 版本、数字样本，不能推广所有字体或数学排版。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-position
- https://drafts.csswg.org/css-fonts/#font-variant-position-prop
- https://learn.microsoft.com/en-us/typography/opentype/spec/gsub

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[MDN browser-compat-data #24510：上下标字体原生/合成实现问题](https://github.com/mdn/browser-compat-data/issues/24510)，历史报告作需求；本实验仅检验所有字符有替代 glyph 的固定字串。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
原始未修改 IBM Plex Sans regular 完整内嵌，SIL OFL许可证附带，SHA256 8685116dfbcfa639621631c4af0ad62e52ddeb9979acbec0007ccef2e4801a27。FontTools 确认 GSUB subs/sups 映射和 hmtx、实际轮廓 Y 范围；CDP核验自定义字体4 glyphs、无回退。独立预测 advance 允许逐字形像素量化累计≤2.1px，轮廓边缘允许3px抗锯齿/定位差异。更强验证：字体 cmap 中直接上下标码点与 GSUB 映射指向同名 glyph；真实 CSS variant 黑墨迹掩码逐字节等于显式替代码点 normal 渲染的掩码（2视口×2变体×2字号×2样本=16组）。

|variant|字号|样本|预期字宽|实际字宽|墨迹 bbox|
|---|---|---|---|---|---|
|normal|40px|1234|96.000|96|[11, 39, 102, 67]|
|normal|40px|1111|96.000|96|[11, 39, 102, 67]|
|normal|48px|1234|115.200|116|[11, 36, 122, 70]|
|normal|48px|1111|115.200|116|[11, 36, 121, 70]|
|sub|40px|1234|55.880|56|[10, 52, 63, 67]|
|sub|40px|1111|57.440|56|[10, 52, 63, 67]|
|sub|48px|1234|67.056|68|[10, 52, 74, 70]|
|sub|48px|1111|68.928|68|[10, 52, 74, 70]|
|super|40px|1234|55.880|56|[10, 39, 63, 54]|
|super|40px|1111|57.440|56|[10, 39, 63, 54]|
|super|48px|1234|67.056|68|[10, 36, 74, 54]|
|super|48px|1111|68.928|68|[10, 36, 74, 54]|
只对本字体全部数字有对应专用 glyph 的夹具成立；不测缺字合成或其他字体。
