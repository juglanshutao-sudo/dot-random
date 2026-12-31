# 溢出裁切与滚动诊断台 P825 v0.1.0

只裁剪与隐藏滚动容器常被混淆，且浮动清除可能改变。P393粘性滚动、P556 scrollbar-gutter、P795 paint containment 不同，本项同时测 scrollTop 与 BFC。

hidden 产生可编程滚动容器和 BFC（此块级夹具）；clip 不可编程滚动，且单独不建立 BFC，搭配 flow-root 可含浮动。测试固定高滚动盒与自动高浮动盒，非任意 CSS 组合或性能结论。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/overflow
- https://drafts.csswg.org/css-overflow/#valdef-overflow-clip
- https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_display/Block_formatting_context

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：overflow 为何会影响块级格式化上下文与浮动](https://stackoverflow.com/questions/9943503/why-does-css2-1-define-overflow-values-other-than-visible-to-establish-a-new-b)。该历史讨论不包含现代 clip 现行规则，实验依据规范与当前 Chromium。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 32 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
每个组合实测 scrollHeight=140、clientHeight=60，hidden 赋值截断到 [0,80]、clip 始终0；浮动框 hidden 或 flow-root 高50，否则普通 clip 块仅随12px普通流子盒。
