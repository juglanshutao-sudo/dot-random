# 命名样式集字形实验室 P859 v0.1.0

字体自带 stylistic sets 可改变品牌文字字形，声明成功未必意味着字体真的支持。不同于P731/P811/P827/P843等，本项验证命名样式集 ss01；使用未经修改原始 Jost regular OFL。

FontTools解析 GSUB ss01 的 a 专用替代字形和 hmtx；Chromium CDP 真实字体、DOM advance、截图黑像素；命名样式与显式 ss01 原生像素比较，另用 Pillow RAQM 独立验证字形与宽度。固定字体/字符/字号，无普遍视觉结论。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/@font-feature-values
- https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates
- https://learn.microsoft.com/en-us/typography/opentype/spec/gsub

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：CSS OpenType 指定 stylistic set 的替代字形](https://stackoverflow.com/questions/77843580/css-opentype-how-to-replace-a-single-letter-in-entire-text-with-character-from)。本项验证 Jost 的实际 ss01 和命名功能，不推广跨字体的集编号。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
未经修改的原始 Jost_400Regular.ttf 内嵌，SIL OFL全文附带，SHA256 5a2728ff94598c006a0f262d367216598076dc269fe20f78044843ef08b3842f。FontTools解析 ss01 lookup、hmtx/UPM，Pillow RAQM（0.11.0）独立渲染和字宽预测；RAQM width与FontTools差<0.15，Chromium actual advance允许每字形量化0.5px+0.1px，RAQM与Chromium实际墨迹bbox边长差在有限容差内。命名 @styleset vs 低级 feature-settings ss01 原生黑掩码逐字节相同，原始RGB与RAQM mask hash/full bytes均保留。HHHH控制组不变，a/aaaa 变化。

|模式|字号|字符|FontTools宽|RAQM宽|Chromium宽|
|---|---|---|---|---|---|
|normal|40px|a|19.240|19.234|19|
|normal|40px|aaaa|76.960|76.938|76|
|normal|40px|HHHH|114.400|114.375|116|
|normal|48px|a|23.088|23.094|23|
|normal|48px|aaaa|92.352|92.375|92|
|normal|48px|HHHH|137.280|137.250|136|
|styleset(alt-a)|40px|a|22.800|22.797|23|
|styleset(alt-a)|40px|aaaa|91.200|91.188|92|
|styleset(alt-a)|40px|HHHH|114.400|114.375|116|
|styleset(alt-a)|48px|a|27.360|27.359|27|
|styleset(alt-a)|48px|aaaa|109.440|109.438|108|
|styleset(alt-a)|48px|HHHH|137.280|137.250|136|
仅固定样本与字体/实现，不推断阅读质量或其他文字。
