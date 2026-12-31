# 小型大写真实字形实验室 P875 v0.1.0

品牌排版、小标题的小型大写可来自专用字体字形或合成，声明相同不保证实现相同。区别P731粗斜合成、P859样式集。本项完整原始 Barlow Condensed 带 smcp/c2sc，Jost 缺失为对照，两者均 OFL。

有专用字形时按 FontTools GSUB/hmtx 与独立 RAQM 验证；缺字时比较允许合成/禁用合成的原生 CDP 与像素，不假定合成比例。仅两字体、48px、两个拉丁串与 Chromium，不推广设计或可读性。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-caps
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-synthesis-small-caps
- https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt#tag-smcp

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：如何让字体使用真正 small-caps 而非 fake-small-caps](https://stackoverflow.com/questions/14527408/defining-small-caps-font-variant-with-font-face)与[真实小型大写 glyph 需求](https://stackoverflow.com/questions/77356874/native-html-tag-for-small-caps)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 48 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
未经修改的两原始 OFL 字体，SHA256 {'Genuine': 'dd8271eb0ced7add028539113155a99000c1e62dee2dc48a1b2765c00f4862ab', 'Missing': '5a2728ff94598c006a0f262d367216598076dc269fe20f78044843ef08b3842f'}；完整许可证附带。FontTools证实 Barlow Condensed 包含 smcp/c2sc 的a/A/b/B替换，Jost 两特性均缺失。独立 Pillow RAQM 用相应 OpenType 特性直接渲染，字形/advance源自GSUB/hmtx，RAQM字宽与未量化模型差<0.2px，实际真字形/无合成分支字宽误差≤2.1；独立墨迹范围容差±5横/±3竖像素。CDP验证实际每个样本四glyph均为自定义字体。Barlow 原生 caps 与直接 smcp/c2sc 字形黑掩码逐字节相等，禁止合成不改变它；Jost关闭合成回到原始字形，允许合成时 all-small-caps 改变黑掩码；合成缩放比例不自行假设。

|字体|caps|合成|样本|原生宽度|独立RAQM字形宽度|
|---|---|---|---|---|---|
|Genuine|normal|none|aAbB|82|81.359|
|Genuine|normal|none|AAAA|80|78.750|
|Genuine|normal|small-caps|aAbB|82|81.359|
|Genuine|normal|small-caps|AAAA|80|78.750|
|Genuine|small-caps|none|aAbB|81|80.016|
|Genuine|small-caps|none|AAAA|80|78.750|
|Genuine|small-caps|small-caps|aAbB|81|80.016|
|Genuine|small-caps|small-caps|AAAA|80|78.750|
|Genuine|all-small-caps|none|aAbB|78|77.562|
|Genuine|all-small-caps|none|AAAA|80|78.500|
|Genuine|all-small-caps|small-caps|aAbB|78|77.562|
|Genuine|all-small-caps|small-caps|AAAA|80|78.500|
|Missing|normal|none|aAbB|109|108.922|
|Missing|normal|none|AAAA|128|126.750|
|Missing|normal|small-caps|aAbB|109|108.922|
|Missing|normal|small-caps|AAAA|128|126.750|
|Missing|small-caps|none|aAbB|109|108.922|
|Missing|small-caps|none|AAAA|128|126.750|
|Missing|small-caps|small-caps|aAbB|100|108.922|
|Missing|small-caps|small-caps|AAAA|128|126.750|
|Missing|all-small-caps|none|aAbB|109|108.922|
|Missing|all-small-caps|none|AAAA|128|126.750|
|Missing|all-small-caps|small-caps|aAbB|82|108.922|
|Missing|all-small-caps|small-caps|AAAA|88|126.750|
Jost开启合成的RAQM参考仅为不具相关OpenType特性的原始字形，不作为浏览器合成字宽oracle；实际合成光栅有独立真实原始记录。
