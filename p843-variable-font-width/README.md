# 变量字宽真实字体实验室 P843 v0.1.0

窄屏标题或表格可用变量字体宽度轴保持设计族而非 scaleX；P779数字专用字形、P731合成字体、P827上下标不同。本项原始 Open Sans 可变字体（官方 Google Fonts/SIL OFL），wdth 75–100，独立 FontTools实例化。

依据 FontTools instantiateVariableFont 的 wdth 实例 advance，与原生 CDP 实际字体、真实 DOM 字宽和截图墨迹比较；另用显式 wdth 设置作像素对照。仅这款字体两字串/字号与 Chromium；无视觉质量或跨字体性能推广。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings
- https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：font-variation-settings 不生效与 wdth 轴存在性](https://stackoverflow.com/questions/51105063/css-font-variation-settings-not-working)；[Chrome变量字体官方指南](https://web.dev/articles/variable-fonts)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
原始未修改字体及授权来源均 GET200：[Open Sans variable TTF](https://raw.githubusercontent.com/google/fonts/main/ofl/opensans/OpenSans%5Bwdth%2Cwght%5D.ttf)，[SIL OFL](https://raw.githubusercontent.com/google/fonts/main/ofl/opensans/OFL.txt)，嵌入字体 SHA256 36643644f318a812aab2d2ed3bb98f8cf0872527f835fe9398d95fe6b9adb878。FontTools验证 fvar 两轴，按 wdth 75/87.5/100 和 wght400 独立 instantiateVariableFont 得 hmtx；CDP 证明实际4glyph均自定义字体，字宽误差≤2.1px，保留整数参考。黑墨迹掩码逐字节等于直接显式 font-variation-settings:wdth 的独立实际渲染，24组全部一致。

|wdth|字号|样本|实例advance|实际宽度|黑像素数|
|---|---|---|---|---|---|
|75%|32px|HHHH|67.562|68|424|
|75%|32px|WIWI|59.844|60|440|
|75%|40px|HHHH|84.453|84|804|
|75%|40px|WIWI|74.805|74|740|
|87.5%|32px|HHHH|81.000|80|448|
|87.5%|32px|WIWI|68.406|68|452|
|87.5%|40px|HHHH|101.250|100|736|
|87.5%|40px|WIWI|85.508|86|714|
|100%|32px|HHHH|94.375|96|556|
|100%|32px|WIWI|76.969|78|518|
|100%|40px|HHHH|117.969|120|876|
|100%|40px|WIWI|96.211|96|804|
原始字体授权不涉及别处字体；仅固定当前字体、字号和两个字串。
