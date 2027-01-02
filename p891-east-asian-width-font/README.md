# P891 字幅试样 · 东亚文字 OpenType 宽度实测（探索）

固定8个样本字符串、两份同源真实字体；正例包含 GSUB fwid/pwid，反例移除两项功能，保留同源默认字形与字幅。比较 normal、full-width、proportional-width 在浏览器的 64px DOM 实际布局宽度与独立 Pillow/RAQM 预期宽度；不支持功能与没有这个字形的结果不能混为一谈。双击 `index.html`，字体及 oracle 数据内嵌，无本地文件加载限制或字体安装依赖。

## 需求及来源
真实需求：[Noto CJK #199](https://github.com/notofonts/noto-cjk/issues/199) 提到简体中文字体混排中撇号宽度及 pwid 选择；[#5](https://github.com/notofonts/noto-cjk/issues/5) 讨论引号的比例/全宽变体。存在地区语言选择和字体能力差异，不是简单拉伸字符就能解决。
- [CSS Fonts 4](https://www.w3.org/TR/css-fonts-4/#font-variant-east-asian-prop) 指明 full-width 与 proportional-width 的 OpenType 标签。
- [OpenType Registered Features p–t](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt) 定义 pwid 等功能。
- [Noto Sans CJK History](https://github.com/notofonts/noto-cjk/blob/main/Sans/HISTORY.md) 说明相关替换如何扩展到数字与标点。
- [MDN font-variant-east-asian](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-east-asian) 提醒字体须支持相应功能。
网页例子通常依赖系统字体；这里以相同源的阳性和阴性对照将字体能力与 CSS 属性分离，同时保留独立 shaping 数据。

## 字体和许可
来源 Debian `fonts-noto-cjk`，原始 NotoSansCJK-Regular.ttc 中 Noto Sans CJK SC (index 2)，版本 2.004。两份试验派生子集重命名为 WidthLab Positive / WidthLab Control，保留原始版权和 SIL Open Font License 1.1，见 FONT-LICENSE.txt。原始授权项目 [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk)。并非原始字体发行或品牌背书。版权：© 2014-2021 Adobe；Debian 包记录 Google Corporation 2010–2012。子集仅覆盖8个实验串。独立 OTF 文件允许复验，HTML 内嵌相同字节。

## 实验和结果
- `python make-font.py` 使用 FontTools 子集化（需要原包），输出附带 hash 记录。
- `python font-test.py` 验证 feature tags、覆盖全部样本、命名和48个独立 RAQM 布局宽度。V0 缺少资产而红测；真实资产生成后通过。正例 "ABC 123" 242.67px → full-width 448px；"ＡＢＣ１２３" 原384px → proportional-width 228.33px；"漢字仮名" 三模式相同256px。反例八个字符串三模式完全一致。具体原始宽度见 oracle.json。
- `python browser-test.py` 用真实 Chromium 测量48组 DOM 宽度并与 RAQM 对照；可指定 CHROMIUM_EXECUTABLE。V2 通过独立字体检查和 HTML/JS 静态检查。
- 当前环境 Chromium 启动受限，V3 原生 CSS 端测试和桌面/320px截图待运行。我们不把 RAQM 结果冒充浏览器实测。结论严格限制在所附字体派生子集与样本；不同字体、平台、排版上下文可有不同结果。
