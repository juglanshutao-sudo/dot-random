# P410 下载名解码纸
RFC6266/8187有限ASCII头值解析；token/quoted-string、重复参数拒绝、filename*严格UTF8 attr-char/%HH、有限语言tag、扩展优先、普通名百分号不解码。不支持历史charset/容错回退，名称仅不可信建议，有限路径/控制/跨平台风险提示，不下载/保存或授权实际文件名。
## 核实资料需求
- [RFC6266](https://www.rfc-editor.org/rfc/rfc6266.html)：实际响应建议文件名及安全告警。
- [RFC8187](https://www.rfc-editor.org/rfc/rfc8187.html)：扩展字段UTF8百分号。
- [MDN Content-Disposition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition)：实际下载格式需求。
## V0–V3
V0红测、V1词法与严格扩展、V2原始值安全警示、V3锁定真实Chrome路径/UTF8/长串双宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
