# 原生颜色输入有效性台 P796 v0.1.0

颜色控件常误把 CSS 可接受颜色字符串与原生 color value 格式等同；实际记录浏览器规范化，不宣称所有新颜色语法兼容。

此页面只有传统 color input 默认属性。六位十六进制规范化和无效值回退由当前浏览器决定；短色码、命名色和现代 CSS 色值的接受情况仅列实测。required 不代表允许为空；表单数据保持实际 value。无网络请求，无文件保存。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color
- https://html.spec.whatwg.org/multipage/input.html#color-state-(type=color)
- https://developer.mozilla.org/en-US/docs/Web/API/ValidityState

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：旧版 color input 默认色与短十六进制值](https://stackoverflow.com/questions/14943074/html5-input-colors-default-color/14943162)，只作历史需求；本次重新测 Chromium，不把旧报告当作当前所有浏览器规则。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 34 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。

|赋值|CSS.supports color|当前原生 value|说明|
|---|---|---|---|
|#12abEF|True|#12abef|sanitized value|
|#123456|True|#123456|sanitized value|
|#ABC|True|#000000|legacy fallback|
|red|True|#000000|legacy fallback|
|rgba(1,2,3,0.5)|True|#000000|legacy fallback|
|color(display-p3 1 0 0)|True|#000000|legacy fallback|
|(空)|False|#000000|legacy fallback|
|not-a-color|False|#000000|legacy fallback|
未声明 alpha/colorspace；现代颜色字符串回退为黑色明确记为当前浏览器传统模式，不说明新规范不支持。真实 locator.fill 触发原生 input 事件，未操作系统颜色选择器。
