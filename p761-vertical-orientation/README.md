# 竖排字符方向观察台 P761 v0.1.0

竖排界面里拉丁字母旋转/直立影响换行与占位；P361 测逻辑布局轴，本项比较逐字 inline 几何。

彩色背景显示实际 inline 元素边界，竖排 mixed 中拉丁字符通常侧转，upright 直立。对固定字体和两个字号测 DOMRect，不把几何直接等同于墨迹，也不推广语言或浏览器。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode
- https://developer.mozilla.org/en-US/docs/Web/CSS/text-orientation
- https://drafts.csswg.org/css-writing-modes/#text-orientation

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：如何让字母自上向下堆叠，而非旋转整行](https://stackoverflow.com/questions/510068/how-do-i-make-text-run-top-to-bottom-in-css/510079)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 16 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
