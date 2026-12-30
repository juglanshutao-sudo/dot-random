# 表格字节实验室 P443 v0.1.0
打开 index.html 即可。实际需求：同一份传输内容用 CSV/JSON 的网络、磁盘开销不等，CSV 的字段转义和编码尤其容易导致错误估计。RFC 7111 强调 CSV charset，RFC 8259 规定互操作 JSON UTF-8，实际开发者需要同时验证往返一致及真实字节。
参照（公开已核实）：[RFC 4180](https://www.rfc-editor.org/rfc/rfc4180.html) CRLF/引号转义，[RFC 7111](https://www.rfc-editor.org/info/rfc7111/) CSV UTF-8 默认建议，[RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html) JSON 字符串/UTF-8，[RFC 7493](https://www.rfc-editor.org/rfc/rfc7493.html) 避免孤立代理字符。实现是明确的子集：1–200×1–8 字符串矩形，每格≤500 UTF-16 单元，非公式、有效Unicode且除 CR/LF 之外无 C0/DEL 控制字符。无表头、无 BOM、不压缩、空字段显式引号，CSV每行CRLF包括最后一行；JSON紧凑数组。仅本地纯文字展示，非电子表格导入器。
**实测探索**：3 内容池×3种子×4行数×3列数=108组，逐表比较完整UTF8字节，CSV/JSON独立解码等于原始矩阵。Chromium 真实布局下每宽108组共216组；Python 独立 CSV语法解码+JSON解码；再以Python重构全部序列并核对原始归档 SHA。CSV 比 JSON 小：普通36/36（差值−3401…−4 B），引号换行36/36（−932…−2 B），多语言36/36（−2304…−2 B）；仅该编码约定与样本范围，不能推论其他CSV方言/字段名JSON/空格缩进/压缩/类型信息。
V0：先写严格转义、空格与孤立代理边界、108样本单测，保留缺模型失败日志。V1：实现生成、验证、编码和有限CSV解析，Node测试全部通过。V2：界面、实际两宽离线实验、编辑失效、非法及合法UI输入；归档108对完整原始字节内容。V3：独立Python重建对应编码、验证SHA、统计差值并保存日志。作者复算不是独立评审。
复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。evidence/experiment.json.gz 无损gzip，解压SHA在 experiment.sha256。
