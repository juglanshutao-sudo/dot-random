# RTL滚动方向观察台 P713 v0.1.0

双向界面的滚动按钮常因假定 scrollLeft 非负而失效。P361 测逻辑轴，P570 测对齐；本项目测赋值与物理边界。

滚动数值不是滚动距离的绝对值。此 Chromium 有 overflow、无 border、固定 500px 内容；LTR 可用 [0,max]，RTL 可用 [-max,0]。方向改变并重新赋值；边界由 DOMRect 实测，不泛化历史浏览器或弹性回弹。拖动原生滚动条或修改目标。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollLeft
- https://drafts.csswg.org/cssom-view/#dom-element-scrollleft
- https://developer.mozilla.org/en-US/docs/Web/CSS/direction

V0：错误基线断言见 browser_test.py 的 negative 阶段（旧假设预期失败）。V1：原生控件/DOM/SVG 实现。V2：执行实际 Chromium 测试及取样。V3：中文离线界面，1440/320截图、窄屏无横向整页溢出及独立可复核断言。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：RTL 滚动值与端点判断](https://stackoverflow.com/questions/24485043/jquery-scrollleft-in-rtl-direction-different-value-in-firefox-chrome)（历史浏览器报告，仅作为需求，不将旧实现当作当前结论）。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 56 条实际测试记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 见 evidence。
