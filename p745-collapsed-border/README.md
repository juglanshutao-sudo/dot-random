# 表格边框冲突实测尺 P745 v0.1.0

表格相邻边框常因折叠模式出现意外颜色与宽度；P377 测跨度，P409 测 table-layout，本项测真实冲突边像素。

固定一行两列、实色且无外围边框；separate 保留边与 6px 间距，collapse 合并边，hidden 优先，同样式较宽优先，等宽时本 LTR 同级单元格由左边获胜。用原生截图中共享边和间距的实际像素论证，不涉及完整样式优先级或所有浏览器。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse
- https://www.w3.org/TR/CSS2/tables.html#border-conflict-resolution
- https://developer.mozilla.org/en-US/docs/Web/CSS/border-spacing

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：折叠边框的相邻单元格颜色冲突](https://stackoverflow.com/questions/4096390/table-border-color-in-css-with-border-collapse)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 32 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
