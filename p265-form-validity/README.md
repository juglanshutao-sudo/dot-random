# P265 表单校验观察台
实际浏览器原生input的validity flags、checkValidity()和validationMessage。支持number/text/email/url及required，number有限min/max/step（any或正数），其余仅固定低复杂度ASCII pattern。无form、无提交、无外联，无真实邮件或URL访问，不执行任意正则。原生清洗badInput与语言、浏览器有关，不模拟；不保证服务端校验。
## 需求与参照
- [HTML constraint validation](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constraints)：原生约束、validity语义。
- [MDN ValidityState](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState)：浏览器实际flag接口。
- [MDN Constraint Validation Guide](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation)：真实网页开发校验和边界需求。
## V0–V3
V0五组先写失败测试；V1有限安全约束配置；V2实际控件及validity观察；V3真实Chrome required/type/pattern/range/step，长输入两宽无溢出，离线无提交。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
