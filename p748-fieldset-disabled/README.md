# 禁用字段集表单提交观察台 P748 v0.1.0

多区块表单禁用时，首 legend 的控件仍能操作/提交，隐藏的 disabled 控件不进入 FormData。以实际原生构造对象测，不发送信息。

首 legend 子孙是禁用 fieldset 的例外，但自身的 disabled 仍优先；第二 legend 和主体被禁用，组外不受影响。未选中的 checkbox 始终不进入 FormData。固定名称且非提交按钮，仅观察本地表单数据。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fieldset
- https://html.spec.whatwg.org/multipage/form-elements.html#the-fieldset-element
- https://developer.mozilla.org/en-US/docs/Web/API/FormData/FormData

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：如何区分控件自身 disabled 与 fieldset 的继承禁用](https://stackoverflow.com/questions/77225218/how-do-i-check-if-a-form-element-input-or-button-etc-is-disabled-by-itself-or)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 16 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
第二个直接 legend 故意构造非合规 HTML，用来验证 first legend 例外的边界；生产表单应只有一个直接 legend。组外、首 legend 和主体为正常机制。FormData 部分含真实用户填写和取消选框交互。
