# P395 二进制装箱对照
同语义JSON与CBOR有限子集：安全整数、布尔/null、合法UTF8文本、定长数组、定长唯一文本键map，最短参数头、JS映射顺序；非完整/确定性CBOR或通用跨语言数据转换。无浮点、tags、byte strings、不定长；解码拒绝重复键、截断/多余/非最短参数。生成三类同输入，紧凑JSON UTF8，真实CBOR回环验证。未压缩、未计时，不声称性能。
## 需求与核实参照
- [RFC8949](https://www.rfc-editor.org/rfc/rfc8949.html)：主要类型、编码和安全文本键子集。
- [RFC8259](https://www.rfc-editor.org/rfc/rfc8259.html)：JSON UTF8。
- [CBOR overview](https://cbor.io/)：实际小消息表示的需求。
## V0–V3
红测先验，V1实际encoding/decoding，V2图与bytes导出，V3 108组合（12seed×3规模1/16/128×3分布）和独立Python直接规范字节编码oracle，实际Chrome max256记录。raw evidence/experiment.json.gz + 原SHA；node experiment.cjs; python oracle.py。实际结果：
numbers 36 CBOR less 36 JSON less 0 ties 0 sum JSON/CBOR 36365 13968
text 36 CBOR less 36 JSON less 0 ties 0 sum JSON/CBOR 88669 61711
nested 36 CBOR less 36 JSON less 0 ties 0 sum JSON/CBOR 83014 43374
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
v0.1.1 独评发现编码总限与解码不一致；编码每次append检查共同300000字节上限，正好300000往返、300001及超预算拒绝。失败回归 evidence/v011-budget-red.txt 保留。
