# 绘制隔离裁剪实验室 P795 v0.1.0

溢出容器中绝对定位与固定定位元素的裁剪、命中行为不同；P476 包含块、P555 尺寸隔离不同，本项对比 paint containment 和 overflow 的真实像素与 hit-test，不做性能宣传。

固定外层 transform 为局部 fixed 包含块；父容器 paint containment 会另建 fixed 包含块并裁剪到父区。overflow:hidden 对普通绝对定位子元素裁剪，但在此结构中不裁剪其包含块位于祖先的 fixed 子元素。用实际矩形、指定像素与命中核验，只对这个 Chromium 夹具有效。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/contain
- https://drafts.csswg.org/css-contain/#containment-paint
- https://developer.mozilla.org/en-US/docs/Web/CSS/overflow

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：fixed 子元素能否越过 overflow:hidden 的祖先](https://stackoverflow.com/questions/74481910/escape-a-containing-block-for-fixed-elements-with-overflow-hidden)与[CSSWG 6202 对 paint containment 裁剪的讨论](https://github.com/w3c/csswg-drafts/issues/6202)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 16 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。

|contain|overflow|position|子左上相对舞台|父外点(125,45)像素|命中|
|---|---|---|---|---|---|
|none|visible|absolute|105,35|[224, 68, 56]|child|
|none|visible|fixed|65,15|[224, 68, 56]|child|
|none|hidden|absolute|105,35|[255, 255, 255]|probe|
|none|hidden|fixed|65,15|[224, 68, 56]|child|
|paint|visible|absolute|105,35|[255, 255, 255]|probe|
|paint|visible|fixed|105,35|[255, 255, 255]|probe|
|paint|hidden|absolute|105,35|[255, 255, 255]|probe|
|paint|hidden|fixed|105,35|[255, 255, 255]|probe|
固定外层 transform 工作夹具构成局部包含块；蓝点测试时隐藏。实际 DOMRect、hit test、像素三项互相校验，无性能结论；普通截图蓝点用于视觉定位。
