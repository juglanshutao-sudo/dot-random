# P235 同字不同码实验室
探索假设：UTF8字节严格相等去重与规范等价查找是否得到相同结果？有效Unicode字符串的UTF8字节序列可按原字符串严格匹配；NFC/NFD以规范等价归类，NFKC单列兼容等价，可能破坏语义/样式，非默认替代。不trim、不casefold、不删除空格，孤立代理项拒绝；行输入不是原始文件字节，文本框换行规范化明示。
## 真实证据
14个对类型 ×6前缀上下文=84对168记录。8个实际UAX15图1/图2/表5示例类型（Ç、q组合标记顺序、Hangul、Ohm、Angstrom、圈号、半角片假名、NBSP），6个原创新例（重音、连写、大小写、完全重复、变化选择符、重音不同）。每对独有前缀防止跨族偶然碰撞。独立 Python unicodedata 对每对4种策略及168记录唯一数/重复组逐项验真。源JSON、summary、oracle日志皆保存，不将少量模拟样本推广为普遍频率。
## 核实参照
- [Unicode UAX15](https://unicode.org/reports/tr15/) §1.1 图1/2及表5：规范/兼容真实示例和边界。
- [ECMAScript String.normalize](https://tc39.es/ecma262/#sec-string.prototype.normalize)：真实浏览器规范化API。
- [Python unicodedata](https://docs.python.org/3/library/unicodedata.html)：独立实现对照、文本规范化需求。
## V0–V3
V0五组先写测试失败；V1严格输入/四种查找去重、固定84对真实实验及Python独立真值；V2交互查询和完整数据导出；V3实际Chrome查找canonical/compat差别、全数据和导出、1440/320长行号列表。
复现 node build.cjs; node --test model.test.cjs; node experiment.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测非独评。
