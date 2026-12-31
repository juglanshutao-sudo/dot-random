# 内容跳过与隐藏实验台 P809 v0.1.0

条件显示面板常需要保持外框或只跳过内容，普通 visibility:hidden 与 content-visibility:hidden 效果不同。与旧 P540 contents-grid 及 P795 paint containment 不同。

content-visibility:hidden 跳过内容，但外框可仍绘制；本自动高父框失去子内容尺寸，保留 padding。visibility:hidden 保留布局但整框不可见且不命中。固定高度时两者外框占位相同。该实验仅固定此夹具，不推断渲染性能；测试不主动读取被跳过子节点的矩形。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/content-visibility
- https://drafts.csswg.org/css-contain/#content-visibility
- https://developer.mozilla.org/en-US/docs/Web/CSS/visibility

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[Chrome 官方开发指南：延迟重内容渲染与隐藏面板](https://developer.chrome.com/docs/modern-web-guidance/guides/performance/defer-rendering-heavy-content)与[WICG content-visibility 设计说明](https://github.com/WICG/display-locking/blob/main/explainers/content-visibility.md)。仅作真实需求，不报告性能或辅助技术测试。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 12 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
判断固定父盒的实际尺寸、后续盒位置以及两个固定点像素和元素命中；不读取被隐藏内容的布局，避免测量本身触发隐藏内容计算。
