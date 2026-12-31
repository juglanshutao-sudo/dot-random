# 下划线避墨光栅实验室 P763 v0.1.0

文本下划线穿过 g/y/p/q 等下降部可能损害可读性；不同于 P731 合成字体，本项测实际装饰线避开字形后的红像素变化。使用嵌入可再分发 DejaVu Sans 常规 WOFF 子集，限定样本。

红色下划线与黑色字形分离取样。auto 可能避开下降部，none 保持线条（实际相交后的色彩由光栅决定）。固定字号、字重、颜色、浏览器版本和两个样本；不评价通用字体或可访问性质量。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-skip-ink
- https://drafts.csswg.org/css-text-decor/#text-decoration-skip-ink-property
- https://developer.mozilla.org/en-US/docs/Web/CSS/text-underline-offset

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[CSSWG 4493：下划线厚度对 skip-ink 缝隙的影响](https://github.com/w3c/csswg-drafts/issues/4493)与[CSSWG 799：下降部穿过下划线的文字装饰需求](https://github.com/w3c/csswg-drafts/issues/799)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 16 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
字体由本地 DejaVuSans.ttf 使用 pyftsubset --text='gypqjHIME' --flavor=woff 生成。FontTools 核实 400 正体及所有所测字符；CDP 确定实际自定义字体无回退。嵌入 SHA256 8ef201de67bbaa0828302c44ff2ec08d8aa42cbceb44399db4e4706089d1a1bb，附许可证。以红>150、绿蓝<90计红色像素，固定颜色阈值、截图尺寸与字体。

|样本|下划线偏移|auto/none|红像素数量|
|---|---|---|---|
|gypq|1px|auto|180|
|gypq|3px|auto|164|
|HIME|1px|auto|448|
|HIME|3px|auto|448|
|gypq|1px|none|370|
|gypq|3px|none|345|
|HIME|1px|none|448|
|HIME|3px|none|448|
无下降部 HIME 为控制组；只对上述两个样本、两个偏移和当前 Chromium 的结果成立。
