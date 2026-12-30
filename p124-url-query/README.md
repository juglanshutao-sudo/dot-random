# P124 查询串解码镜
本地URL/query字符串解析与编码比较（20000字符、1000个段）。URL只接受绝对HTTP(S)，拒绝用户信息、原始空白/控制符/反斜杠及错误百分号UTF8；使用浏览器WHATWG URL对象做纯解析、规范化（可能变更主机大小写/IDNA、默认端口、路径点段）；原始query取第一个?到#前，原始fragment另存。绝不导航、打开、fetch或传输URL。不做URL安全判断/恶意链接识别。
query单独输入裸查询（不含前导?；#须写%23），按&分割首个=。RFC3986本身只定义组件和转义规则，左列是明示应用层约定（+为字面，保留空段/裸键，只有unreserved不编码）。右列WHATWG form约定（+→空格，忽略空段，重复键有序，裸键序列化=，空格为+，*保留而~编码）。两侧均拒绝孤立代理、非法%或UTF8（比原生form解析更严格），只解码一次。用JSON字面展示值，导出audit JSON而非可点击链接。
## 公开需求及依据
- [RFC3986](https://www.rfc-editor.org/rfc/rfc3986.html) 通用URI组件、reserved/unreserved、百分号编码。
- [WHATWG URL Standard](https://url.spec.whatwg.org/) URL解析规范化、form parser与编码。
- [MDN URLSearchParams getAll](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/getAll) 重复参数需要保留值列表。
## V0–V3
V0 优先测试重复/裸键/+及非法编码；V1严格组件比较和URL纯解析；V2并列字段表、原始/规范化数据与JSON导出；V3真实Chromium验证差异、错误、导出及无任何外网/手机适配。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
