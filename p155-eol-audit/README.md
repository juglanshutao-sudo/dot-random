# P155 行尾字节尺
用户主动选择文件，或使用原创混合序列；按原始字节读取（不是textarea自动规范化）；≤5MiB UTF-8严格验证（可含EF BB BF BOM），拒绝非法UTF8及常见ASCII控制字节（除了TAB/CR/LF）。不猜测其他编码或判定所有有效UTF8是否文本。CRLF先配对、其余单CR/LF。逻辑行无额外EOF空行，BOM-only/空文件0行；末尾ASCII空格/Tab字节包含无换行EOF行。前60行/180码元预览，原文本用DOM textContent。转换仅替换换行序列，不改其他字节、不增加/删除末尾换行、不修剪空白、保留BOM；原换行类型信息无法从统一副本恢复，不宣称整个文件字节完全不变。下载新副本，不上传/覆盖原文件，异步读文件清除旧结果。
## 需求及三参照
- [Git gitattributes](https://git-scm.com/docs/gitattributes) 跨系统LF/CRLF规范化及编码边界。
- [EditorConfig Specification](https://spec.editorconfig.org/) 末尾空白、final newline、end_of_line为独立配置。
- [Unicode UTF/BOM FAQ](https://unicode.org/faq/utf_bom.html) UTF8 BOM签名/非法字节。
## V0–V3
V0先测混合/尾空白/BOM/空EOF/非法；V1字节扫描和只替换换行；V2原始文件选择、预览和副本下载；V3 Chromium合成文件输入、Python独立逐字节比对、无效/失效/手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
