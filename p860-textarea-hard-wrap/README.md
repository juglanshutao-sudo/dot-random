# 文本域硬换行提交观察台 P860 v0.1.0

输入框视觉自动换行与真正提交换行不同，影响日志、纯文本格式；与P732maxlength不同，本项测原生wrap hard表单序列化。

soft 保留编辑 value 中原有换行；hard 按实际 cols/换行规则为提交加入换行，具体断点由浏览器决定。测试固定非空格 ASCII 字符夹具与显式 LF，另在离线浏览器内拦截真正的 POST 编码，未发送外网。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea
- https://html.spec.whatwg.org/multipage/form-elements.html#the-textarea-element
- https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：textarea 视觉换行如何变为提交中的换行](https://stackoverflow.com/questions/7165693/insert-an-n-instead-of-wrapping-text-in-a-textarea)及[读取 wrap=hard 提交前的实际格式](https://stackoverflow.com/questions/2140573/html-textarea-use-javascript-to-get-wrapped-text/65621174)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
所有24状态以 monospace ASCII 固定夹具独立测 Canvas M advance、实际 clientWidth 减 padding、floor 容量，然后对显式 LF 每行定长切分验证 hard 序列化；cols8/12在此浏览器实际容量9/14，不等于一般 UA 固定规则。真正浏览器原生 form.submit POST 至 example.invalid 仅被 Playwright 本地离线路由捕获/fulfill，无外部网络传输。原始 URL 编码与 FormData 独立验证，POST LF规范化为CRLF；测试页面默认禁止提交，没有该外部 action。

