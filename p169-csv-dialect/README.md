# P169 分隔符侦察台
本地有限 CSV 方言诊断，文本粘贴/UTF8严格解码本地选取文件（最多800000字节、200000字符、3000记录、200字段）。保留原始文件/样例字符串（含可选BOM去除），textarea编辑时浏览器会规范化换行。固定候选, ; TAB |，双引号仅字段开始、内部双引号转义，闭引号后只能分隔/端行/EOF，支持内部CR/LF、外部CRLF/LF/CR（统计只数逻辑记录边界）、空字段及空行（一字段），最后端行不额外新记录。无自定义语法。推断只在>=2记录且各记录同宽>=2字段的候选中选唯一；多候选/无候选必须手选。合法并不意味着唯一真实方言，手选异宽允许预览与诊断，无表头推断或数据修改；前15记录20列原文本显示。
## 需求及核实参照
- [RFC4180](https://www.rfc-editor.org/rfc/rfc4180.html) quoted多行、双引号转义、末行可无端行。
- [W3C Tabular Data Model](https://www.w3.org/TR/tabular-data-model/) 方言、分隔符和记录边界差异。
- [Python csv.Sniffer](https://docs.python.org/3/library/csv.html) 现实解析器需要推断且可能等价候选；本作不武断优先。
## V0–V3
V0 测试先行多行/歧义/不规则/严格引号；V1有限字面解析与候选诊断；V2手选、原始文件及预览；V3实际Chromium原始文件CRLF、歧义、错误、1440/320截图/离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
