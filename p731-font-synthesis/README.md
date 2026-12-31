# 字体合成实测实验室 P731 v0.1.0

缺少真实粗斜字形时，作者可能误以为 font-weight/style 不生效或字体已变；P699 测 kerning，本项目独立测字体合成。使用实际授权 DejaVu Sans 常规 WOFF 子集，只有一个 @font-face 常规声明。固定拉丁字形测试，不推断 CJK 或所有浏览器。

假设：缺少真实粗/斜字形时，允许 weight/style 会改变光栅；none 时可能与常规基准一致。以同一 Chromium、同一字体与四种声明实测，真实字体使用 CDP 验证与像素证据。此结果不评判字体品质，不泛化。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-synthesis
- https://drafts.csswg.org/css-fonts/#font-synthesis
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-synthesis-weight

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[公开开发者问题：Chromium 中 italic 显示为人工合成](https://github.com/github/mona-sans/issues/102)，声明 none 后无斜体；本实验不复现其特定字体，只查单一正文字体情况下 UA 合成。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 32 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。

字体由 /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf 本地开源文件使用 pyftsubset --text='AgHMWide 0123456789' --flavor=woff 生成。嵌入字形子集 SHA256: 914a9972ab494872e4dd5daf6cdf63ca59b9c428ccc0659d59d5e4124523d15c。FontTools 证实 weight=400 italicAngle=0，四个字形全部存在；CDP CSS.getPlatformFontsForNode 验证实际 4 glyphs 皆使用单一自定义字体，无回退。许可文件附带，作者不声称任意字体、渲染器或平台一致。

| 合成声明 | 字重 | 字样 | 暗像素数（灰度<128）|
|---|---|---|---|
|none|400|normal|2120|
|none|400|italic|2120|
|none|700|normal|2120|
|none|700|italic|2120|
|weight|400|normal|2120|
|weight|400|italic|2120|
|weight|700|normal|2925|
|weight|700|italic|2925|
|style|400|normal|2120|
|style|400|italic|2125|
|style|700|normal|2120|
|style|700|italic|2125|
|weight style|400|normal|2120|
|weight style|400|italic|2125|
|weight style|700|normal|2925|
|weight style|700|italic|2956|

