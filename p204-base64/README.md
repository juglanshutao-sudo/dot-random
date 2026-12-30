# P204 六位编码验算台
RFC4648 Base64标准/URL-safe字母表+显式填充/无填充策略，严格校验字符、尾填充、长度、未使用位（解码后重编码等值）。UTF8输入禁止孤立代理，HEX只接受完整字节，解码不丢BOM，非法UTF8文本不可用但原字节HEX保留。文本框可能规范化换行，需按字节使用HEX。无网络、上传、解密或执行。限制20k UTF16、180k HEX字符、133336 base64字符、100k字节。
## 需求与核实参照
- [RFC4648](https://www.rfc-editor.org/rfc/rfc4648.html)：标准/URLsafe字母表、未用位、规范填充规则与测试向量。
- [WHATWG Encoding](https://encoding.spec.whatwg.org/)：TextEncoder、fatal TextDecoder及BOM行为，规范UTF8。
- [WHATWG HTML Base64 utility methods](https://html.spec.whatwg.org/multipage/webappapis.html#atob)：浏览器原语允许较宽松输入，实际开发需要额外协议严格验证及字符编码处理。
## V0–V3
V0 RFC向量、非法位、UTF8边界先写失效测试；V1字节模型与规范性重编码；V2三种模式和显式策略；V3真实Chrome二进制、错误、Unicode、清除旧结果、离线双尺寸。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。
