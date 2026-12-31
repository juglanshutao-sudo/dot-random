# 单选组必填与提交观察台 P764 v0.1.0

单选组选中、禁用与必填可能导致 form valid 但没有成功提交字段；仅合成表单，无网络提交。

同名且同 form owner 的 radio 构成组；一个 required 控件可能约束组中其他可验证控件。禁用控件不提交，但已选状态仍可能影响组有效性。另一个 form 的 choice 独立。以原生 checkValidity 和 FormData 显示区别，实际用户可点击。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/radio
- https://html.spec.whatwg.org/multipage/input.html#radio-button-state-(type=radio)
- https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valueMissing

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：同名 radio 组是否每个控件都需要 required](https://stackoverflow.com/questions/8287779/how-to-use-the-required-attribute-with-a-radio-input-field)，技术规则以 HTML Standard 为准。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 24 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
必填且禁用的已选 A 仍使组有效，但 FormData 无 choice；真实交互（先选 A 再禁用，再选 B）也复核。另一个表单的 C 保持已选，不满足当前表单；取消全部属于实验脚本动作，不是原生 radio UX。
