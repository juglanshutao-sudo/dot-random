# 列表标记换行定位台 P729 v0.1.0

长列表编号与段落换行对齐问题：inside 会占首行空间，outside 不占首行内容位置；不同于 P474 SVG 路径标记。

黄色为实际 inline 文字范围，绿色为 li 内容框。inside 的标记与首行同一行盒；outside 标记位于列表项块外。固定 LTR、正常换行、无边框/边距的测试场景，禁止对任意复杂列表类推。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/list-style-position
- https://drafts.csswg.org/css-lists/#list-style-position-property
- https://developer.mozilla.org/en-US/docs/Web/CSS/::marker

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：CSS reset 后列表第二行跑到标记下](https://stackoverflow.com/questions/11556493/second-line-in-li-starts-under-the-bullet-after-css-reset)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，12 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
