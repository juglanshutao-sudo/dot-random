# 强制色调浏览器实验室 P747 v0.1.0

高对比度用户可能遇到作者颜色被替换或控件没被适配；不同于 P715 明暗主题，本项模拟 forced-colors 并验证 author opt-out。仅 Chromium 模拟，不等同真实操作系统。

假设：Chromium 模拟 forced-colors active 时，auto 允许替换作者颜色，none 在所测色板保留作者颜色。比较实际计算色值、色块和原生控件像素；不做可访问性等级、视觉质量、OS范围或性能宣传。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/forced-color-adjust
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors
- https://drafts.csswg.org/css-color-adjust/#forced-colors-mode

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[Chrome 官方强制色调设计指南](https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/visual-design/color.md)及[开发者公开问题：Windows高对比模式替换作者颜色](https://github.com/orgs/tauri-apps/discussions/11083)。这些是选题动机，不等同本实验模拟环境。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 32 条实际记录，8 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。

|强制色调模拟|请求的媒体偏好|adjust|红色板真实像素|原生按钮取样像素|
|---|---|---|---|---|
|none|light|auto|[230, 60, 65]|[239, 239, 239]|
|none|light|none|[230, 60, 65]|[239, 239, 239]|
|none|dark|auto|[230, 60, 65]|[239, 239, 239]|
|none|dark|none|[230, 60, 65]|[239, 239, 239]|
|active|light|auto|[255, 255, 255]|[255, 255, 255]|
|active|light|none|[230, 60, 65]|[255, 255, 255]|
|active|dark|auto|[0, 0, 0]|[0, 0, 0]|
|active|dark|none|[230, 60, 65]|[0, 0, 0]|
Chromium 模拟并非操作系统对照实验；none 不是常规设计建议。只在固定夹具、浏览器版本及测试颜色下比较。
