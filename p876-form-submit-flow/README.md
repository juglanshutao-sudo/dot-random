# 表单提交者与验证流程台 P876 v0.1.0

表单代码可能用错 form.submit 绕过 required 和 submit event，或者遗失提交按钮名称；P394只观察FormData不真正提交，本项原生流程与离线 POST 拦截。

requestSubmit 走验证与 submit 事件并保留提交者，formnovalidate 可跳过验证；无参数 requestSubmit 没有按钮提交者。直接 form.submit 绕过验证与 submit 事件、不带按钮字段。实际测试在离线浏览器捕获合成 POST，不访问任何外网。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit
- https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit
- https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：为什么直接 form.submit 不触发 submit listener](https://stackoverflow.com/questions/74101644/why-doesnt-event-listener-trigger-when-submit-is-called)及[submit 与 requestSubmit 验证行为](https://stackoverflow.com/questions/37705108/javascript-e-preventdefault-not-working-on-submit?noredirect=1)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
两种必填值状态×六个原生操作×两个视口，共24状态。验证失败仅 invalid 事件，formnovalidate 与直接submit均提交；前者保留按钮字段及submit事件，后者两者皆无。真正 POST 仅在 Playwright离线路由中拦截/fulfill synthetic example.invalid（保留原始编码与事件），没有网络外传。正常页面直接submit仅本地 about:blank 隐藏iframe，其他提交事件拦截。窄屏初版标题长英文溢出，修复断词与操作栏换行后复测。
