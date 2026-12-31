# 连字功能光栅实验室 P811 v0.1.0

连字可能改变编辑器文本、标签的字宽及字形组合；P699 kerning、P731合成字体、P779数字功能不重合。采用未经修改的 Lato regular 完整字体（OFL授权）并检查真实 GSUB liga。

关闭 kerning 以隔离连字作用。真实 CDP glyph count/字体、OpenType GSUB 查找、hmtx 字宽和黑色像素对照，红线辅助显示文本实际 advance。只验证本字体、三个拉丁字符串与两个字号，不推广阅读体验或其他文字字体。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-ligatures
- https://drafts.csswg.org/css-fonts/#font-variant-ligatures-prop
- https://learn.microsoft.com/en-us/typography/opentype/spec/gsub

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[MDN 社区问题 #36306：font-variant-ligatures 示例字体未实际加载](https://github.com/mdn/content/issues/36306)与[xterm.js 关闭连字需求](https://github.com/xtermjs/xterm.js/discussions/4854)。本项用 CDP 真实字体和字形验证，非推断 CSS 声明。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
内嵌原始未修改 Lato_400Regular.ttf（e82542aed8293f49fc83c4aaea566b1f6b4fc7a9ab5da11e6fb9bc0973b5324b），授权 SIL OFL 1.1附完整许可，保留字体名称。FontTools 解析 GSUB lookup fi/fl 的目标 glyph，hmtx advance/unitsPerEm；CDP 证实每个样本用自定义字体且实际 glyph count 与独立 GSUB 预测一致。未取整 advance 按 per-glyph 最大0.5px误差约束；当前 Chromium 的每字形四舍五入模型也精确吻合。初版0.2px总误差过紧导致 fifi@40 45.6 vs46 不通过，调整后保留未取整参考并单独检验整像素模型。

|声明|字号|样本|实际glyph数量|未取整advance|当前整数advance|实际px|
|---|---|---|---|---|---|---|
|common-ligatures|40px|fifi|2|45.600|46|46|
|common-ligatures|40px|flfl|2|47.520|48|48|
|common-ligatures|40px|abcd|4|83.680|83|83|
|common-ligatures|48px|fifi|2|54.720|54|54|
|common-ligatures|48px|flfl|2|57.024|58|58|
|common-ligatures|48px|abcd|4|100.416|100|100|
|none|40px|fifi|4|47.440|46|46|
|none|40px|flfl|4|47.440|46|46|
|none|40px|abcd|4|83.680|83|83|
|none|48px|fifi|4|56.928|56|56|
|none|48px|flfl|4|56.928|56|56|
|none|48px|abcd|4|100.416|100|100|
黑像素掩码哈希独立于红尾边。abcd 控制组两声明像素一致；fifi@40宽度相同但字形不同，48px宽度改变。不得推广到任意字号、字体、渲染器或阅读体验。
