# P105 表格排字台
有限 GFM 风格表格源码整形，仅独立表头+分隔行+等列数数据行、每行外侧竖线完整、无缩进。分隔3个以上连字符和可选冒号。扫描反斜杠成对保留，不把转义竖线当分隔；偶数反斜杠后竖线仍分隔。保留原始单元内容，去首尾空白；不解析内联、拒绝反引号、代码块、引用层、跨行、TAB和控制字符。TSV首行做表头、严格齐列，去首尾空白并转义反斜杠/竖线（其他Markdown内联符号不转义）。30列/500数据行/100000字符。源码宽度近似，GFM渲染不由本工具控制；预览原始字符串，非HTML。导出UTF8 Markdown。
## 需求及3依据
- [GFM §4.10 Tables](https://github.github.com/gfm/#tables-extension) 表头、分隔行、转义竖线；这里采取更严格子集。
- [GitHub Docs 表格](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables) 表格组织、冒号对齐、竖线转义。
- [CommonMark 0.23](https://spec.commonmark.org/0.23/) 反斜杠与引用/代码块上下文边界；本工具不解释完整Markdown文档。
## V0–V3
V0 先测转义和齐列边界；V1 有限解析与宽度排版；V2 TSV、原文预览和MD导出；V3 Chromium实际导出/错误/失效/手机版和离线测试。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
