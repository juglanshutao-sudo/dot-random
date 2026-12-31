# 原生控件明暗实验室 P715 v0.1.0

暗色网页如果仅修改背景而不通知 UA，原生输入框可能仍采用浅色；要区分系统色、computed style 与真实像素。

假设：声明允许暗色并选用暗色方案时，UA 的系统色及部分控件可能变化。有限探索：Chromium 固定 DPR、两首选模式、四声明、启用/禁用；实际记录 DOM 计算值和截图像素（非 UI 品质、跨浏览器可访问性或性能结论）。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/color-scheme
- https://drafts.csswg.org/css-color-adjust/#color-scheme-prop
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme

V0：错误基线断言见 browser_test.py 的 negative 阶段（旧假设预期失败）。V1：原生控件/DOM/SVG 实现。V2：执行实际 Chromium 测试及取样。V3：中文离线界面，1440/320截图、窄屏无横向整页溢出及独立可复核断言。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[Chrome 开发指南：深浅主题切换时原生控件如何适配](https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/visual-design/dark-mode.md)；另有[CSSWG 讨论 #7561](https://github.com/w3c/csswg-drafts/issues/7561)说明分区切换的具体需要。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 32 条实际测试记录，8 条旧假设失败证据。原始 JSON gzip 与 SHA256 见 evidence。

|声明|Canvas实测像素|输入框实测像素(内部)|按钮实测像素(内部)|
|---|---|---|---|
|light|[255, 255, 255]|[255, 255, 255]|[239, 239, 239]|
|dark|[18, 18, 18]|[59, 59, 59]|[107, 107, 107]|
|light dark|[18, 18, 18]|[59, 59, 59]|[107, 107, 107]|
|normal|[255, 255, 255]|[255, 255, 255]|[239, 239, 239]|
同一 Chromium 版本两媒体偏好、四声明、两禁用状态及两视口。像素绝非计算值替代：原始 RGB 与截取 PNG 的 SHA 均留存；无可跨浏览器推广的结论。
