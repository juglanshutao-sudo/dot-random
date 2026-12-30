# P266 时戳标识拆装台
ULID 26字符128位，48位Unix epoch毫秒与80位HEX尾部，BigInt编码/解码；大小写接受，规范大写，严格拒绝I/L/O/U、连字符、首位>7等非法溢出。尾部用户指定，非随机生成、非安全令牌、不能验证实际生成时间或唯一性。同ms内按尾部字典序非生成先后。UTC可扩展年，排序最多100行。
## 需求与核实参照
- [ULID canonical spec](https://github.com/ulid/spec)：字母表、128位限制及排序用例。
- [Crockford Base32](https://www.crockford.com/base32.html)：5位编码与歧义字符，工具采取ULID严格字符而不是通用宽容解码。
- [ECMAScript Date.toISOString](https://tc39.es/ecma262/#sec-date.prototype.toisostring)：毫秒转换UTC和扩展日期显示。
## V0–V3
V0五组先写失败测试；V1BigInt位段及严格字符；V2双向转换与排序；V3实际Chrome标准示例、极限、溢出、指定尾部及双宽离线。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
