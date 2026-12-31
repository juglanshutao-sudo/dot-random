# 邮箱格式约束观察台 P716 v0.1.0

表单多个邮箱的逗号与每项 pattern 验证经常混淆；只使用合成 example.invalid 地址，不验证存在性、不提交。

动态使用浏览器 ValidityState，不把邮箱有效等同于可投递。multiple 开启后逗号分隔；pattern 对各地址应用；空值由 required 决定。输入可用任意测试文本，离线不保存、不发送；建议仅填写 example.invalid。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/email
- https://html.spec.whatwg.org/multipage/input.html#e-mail-state-(type=email)
- https://developer.mozilla.org/en-US/docs/Web/API/ValidityState

V0：错误基线断言见 browser_test.py 的 negative 阶段（旧假设预期失败）。V1：原生控件/DOM/SVG 实现。V2：执行实际 Chromium 测试及取样。V3：中文离线界面，1440/320截图、窄屏无横向整页溢出及独立可复核断言。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：multiple + pattern 如何检查逗号分隔地址列表](https://stackoverflow.com/questions/19230897/validate-multiple-email-addresses-with-html5)（历史讨论，当前浏览器行为以本实验为准）。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 144 条实际测试记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 见 evidence。
修正记录：早期 v0 模型错误预测尾逗号必触发 patternMismatch；实际 Chromium 中 typeMismatch=true、patternMismatch=false，按观测记录这一有限情形；使用字符类 [.] 明确字面点，避免 JS 字符串转义丢失。
