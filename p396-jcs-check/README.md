# P396 JSON定形印鉴
RFC8785 JCS有限I-JSON子集：安全整数字面量，非小数/指数；严格解析重复键及孤立代理、非字符；递归UTF16排序，数组不改，ECMAScript字符串。负零0、无Unicode归一。真实WebCrypto SHA256，文本也对比，不是签名/collision检测/完整JCS。输入≤24000及嵌套≤30，纯本地。
## 核实需求与参照
- [RFC8785](https://www.rfc-editor.org/rfc/rfc8785.html)：哈希一致性需要确定性JSON及UTF16键顺序。
- [RFC7493](https://www.rfc-editor.org/rfc/rfc7493.html)：I-JSON重复名/非法Unicode限制。
- [MDN digest](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest)：真实SHA256摘要API。
## V0–V3
V0红测、V1严格canonical parser，V2双输入文本摘要，V3独立Python 62 UTF16排序及hashlib、真实Chrome WebCrypto、长文本和双宽。node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
