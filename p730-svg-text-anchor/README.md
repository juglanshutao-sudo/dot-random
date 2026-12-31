# SVG文字锚点方向尺 P730 v0.1.0

双向文字标注中 start/end 与物理左右混淆；P586 测 textLength，P572 测 textPath，本项固定锚点比较真实文字BBox。

红色竖线是固定锚点 x=124，蓝框来自实际 getBBox。LTR start 为左、RTL start 为右；end 反向，middle 居中。仅固定 SVG 普通横排单 chunk 文字，不包含 textPath 或任意 bidi 分段。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-anchor
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/direction
- https://www.w3.org/TR/SVG2/text.html#TextAnchorProperty

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[W3C SVG 工作组 ISSUE-2171：text-align/text-anchor 与 direction 的关系](https://www.w3.org/Graphics/SVG/WG/track/issues/2171)；[SVGWG 对阿拉伯语锚点问题的讨论](https://lists.w3.org/Archives/Public/public-svg-issues/2019Jan/0044.html)。历史讨论只用于需求，规范与当前实测决定结论。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 36 条实际记录，6 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
