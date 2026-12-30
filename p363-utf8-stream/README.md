# P363 字节断流实验
合法Unicode合成文本（排除原有U+FFFD和孤立UTF16代理项），TextEncoder UTF8，字节片固定/LCG可复现长度1..32，独立逐块decode与stream true后flush。ignoreBOM=true保留BOM。引入替代字符数、跨码点边界数、严格fatal是否失败，截断末码点保留部分。非任意非法UTF8解析器。
## 核实资料与需求
- [RFC3629](https://www.rfc-editor.org/rfc/rfc3629.html)：1–4字节编码与非法序列。
- [MDN TextDecoder.decode](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder/decode)：真实流式分块与final flush。
- [RFC6365](https://www.rfc-editor.org/rfc/rfc6365.html)：UTF8编码及BOM讨论。
## V0–V3
V0红测、V1真实Decoder、V2分块可视化/导出、V3 raw evidence/experiment.json.gz、独立Python逐片和流式验证。5文本×16片长度×3 fixed/jitter方案=240完整组，另末码点截断144组。统计：
tail 0 groups 240 stream exact 240 independent exact 75 stream replacements 0 independent replacements 1468 cross-boundaries 661
tail 1 groups 64 stream exact 0 independent exact 0 stream replacements 64 independent replacements 80 cross-boundaries 13
tail 2 groups 48 stream exact 0 independent exact 0 stream replacements 48 independent replacements 56 cross-boundaries 6
tail 3 groups 32 stream exact 0 independent exact 0 stream replacements 32 independent replacements 37 cross-boundaries 3
复现 node experiment.cjs; python oracle.py; node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
