# P90 码元显微镜
实际UTF8、UTF16LE/BE编码解码，展示代码点、字节偏移、十六进制和二进制，下载二进制。在输入限制下手写严格解析算法，UTF8拒绝非法首/续字节、截断、非最短、代理和越界标量；UTF16拒绝奇数字节和代理不成对；编码同样拒绝孤立代理。显式选择端序，不自动识别，BOM视为U+FEFF文字保留（无自动剥离）；不进行归一化。文本最多5000 UTF16码元，解码最多20000字节，十六进制允许连续偶数位或整字节空白分组。字符组与字素不同，控制字符显示标签。
## 需求与核实资料
- [RFC3629](https://www.rfc-editor.org/rfc/rfc3629.html) UTF8有效序列及防非法编码解释。
- [Unicode UTF/BOM FAQ](https://unicode.org/faq/utf_bom.html) UTF16代理对、字节序和UTF8表示。
- [WHATWG Encoding](https://encoding.spec.whatwg.org/) 描述fatal 与 replacement 错误模式，本文使用严格拒绝而非替换。
## V0–V3
V0 先测试UTF8/UTF16、畸形和BOM；V1 自写严格编解码；V2位图、偏移及二进制导出、输入失效；V3 Chromium真实转换/导出字节与错误/窄屏/离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
