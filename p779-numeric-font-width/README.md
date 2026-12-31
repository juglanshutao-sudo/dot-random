# 数字字宽与光栅实验室 P779 v0.1.0

财务列、计时器和动态计数器如果数字比例宽度不同会出现跳动；P699 kerning、P731 合成字体、P763 避墨均不同。本项内嵌 Inter 常规字体，验证 GSUB pnum/tnum 真实功能和许可。

三行分别观察 1111、8888、0123，红线标出 DOM 尾边；使用实际字体 GSUB 条目与 CDP 验证，不仅检查声明。仅 Chromium 固定字体、字号和样本；不推断所有字体支持 pnum/tnum。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric
- https://drafts.csswg.org/css-fonts/#font-variant-numeric-prop
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：价格表中比例数字导致列无法对齐](https://stackoverflow.com/questions/26212555/how-to-access-proxima-nova-tabular-figures-on-a-webpage)，本实验验证 Inter，不推断该问题所用字体。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 12 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
字体由本地 Inter_400Regular.ttf 用 pyftsubset --text='0123456789' --layout-features='*' --flavor=woff 生成，嵌入 SHA256 55e76dc665d2fcb3ae91261d8167650d1424a9212e720e80b6f42c2572c6ac61。FontTools 检查 GSUB pnum/tnum 已保留，十个字符覆盖；CDP 四个实际 glyphs 全部为单一自定义字体。附 SIL OFL 1.1 许可。红像素尾边与黑墨迹分别取样（红>150绿蓝<90、黑RGB均<90），独立黑字形 mask 哈希确证非仅红线位置变化。

|声明|字号|1111|8888|0123|黑像素|
|---|---|---|---|---|---|
|normal|32px|52|80|73|1421|
|normal|40px|64|100|90|2321|
|proportional-nums|32px|52|80|73|1421|
|proportional-nums|40px|64|100|90|2321|
|tabular-nums|32px|84|84|84|1514|
|tabular-nums|40px|104|104|104|2547|
有限结论：所测 Inter 和当前 Chromium 的三个数字串等宽；不将十个 glyph 的覆盖声明当作所有任意长度/脚本或其他字体保证。
