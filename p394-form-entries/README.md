# P394 成功控件验收台
固定安全课堂控件，以原生FormData(form[,submitter])保留顺序/重复键及URLSearchParams本地字符串；手写有限模型验证。阻止所有submit事件，没有真实外部提交。与P265原生表单验证不同（本项目观察entry list）。不模拟文件、fieldset、image、dirname、网络表单换行规范化，不把URLSearchParams当作完整浏览器提交过程。
## 核实需求与资料
- [WHATWG form entry list](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html)：成功控件构造规则。
- [MDN FormData constructor](https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData)：实际JS表单读取及submitter。
- [MDN URLSearchParams toString](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/toString)：编码语义。
## V0–V3
V0红测、V1固定模型、V2原生控件和对照、V3真实Chrome重复字段、submitter、disabled、编码、长串及两宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
