# 布局隔离包含块定位台 P841 v0.1.0

布局隔离会改变定位包含块，可能让固定元素不再相对外层；P795专测paint裁剪、P555尺寸隔离、P476其他祖先包含块，本项测 layout containment 与普通 position:relative 的区分。

外层 transform 建立局部 fixed 包含块；普通 relative 父仅使 absolute 子相对父，layout containment 在此夹具中使 absolute/fixed 子均相对父。通过 DOMRect 和实际越出父框处像素核验，无 paint containment、无裁剪、无性能结论。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/contain
- https://drafts.csswg.org/css-contain/#containment-layout
- https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_display/Containing_block

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[CSSWG #404：layout containment 应否建立 absolute/fixed 包含块](https://github.com/w3c/csswg-drafts/issues/404)与[WebKit #238560 实现问题](https://bugs.webkit.org/show_bug.cgi?id=238560)，历史讨论用作需求，结论仅当前 Chromium。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 16 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
外层 transform 的固定参照原点(0,0)；父(40,20)，实际子位置(80,10)或(120,30)。像素采样确认在父定位的模式下 x170 超过父右边界140处仍绘制红色，不同于 paint containment。
