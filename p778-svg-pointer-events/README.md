# SVG可见绘制与点击命中台 P778 v0.1.0

SVG 图标或地图的透明内部可否响应点击取决于指针命中规则；区别 P714 绘制顺序、P762 变换，本项测真实 hit testing。

这里 fill/stroke 是几何命中规则，不意味着必须有颜料；visiblePainted 还受 visibility 影响。all 包含填充与描边区域。只有一个矩形与背景，非整幅复杂地图，真实点击与 elementFromPoint 两条证据。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pointer-events
- https://www.w3.org/TR/SVG2/interact.html#PointerEventsProperty
- https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：无填充 SVG 路径的点击检测](https://stackoverflow.com/questions/17949547/svg-path-pointer-events-click-detection)及[不可见 SVG 矩形的点击响应](https://stackoverflow.com/questions/50362614/how-to-attach-mouse-events-to-hidden-svg-elements)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 64 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
共 192 次实际 mouse click，每个状态三个点，与 elementFromPoint 独立结果一致。固定到视口左上角作受控采样；正常页面当采样点不在视口明确显示“不在视口”，滚动与 resize 后更新。
