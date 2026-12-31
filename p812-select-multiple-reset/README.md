# 多选菜单提交与重置观察台 P812 v0.1.0

多选菜单选中项的提交顺序常被误认为点击顺序，禁用 option 可能仍选中但不会提交，重置也不同于清空。

selectedOptions 反映被选中项（含被禁用的项），FormData 排除禁用选项，结果按选项 DOM 顺序，而非点选顺序。原生 reset 恢复默认 selected 状态，不重置另一个外部控制器设定的 disabled 属性。实际用户操作与脚本状态测试分开。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select
- https://html.spec.whatwg.org/multipage/form-elements.html#the-select-element
- https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：多选提交顺序为何是选项顺序而非操作顺序](https://stackoverflow.com/questions/47051577/jquery-multiselect-submit-order-is-wrong)与[重置多选菜单需求](https://stackoverflow.com/questions/24771308/how-to-reset-multiple-select-boxes-in-a-form-with-jquery/27800610)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 130 条实际记录，16 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
穷举16种选项子集（C禁用/启用分别测试），对 disabled+selected C 用明确 IDL 脚本构造；其它原生 select_option。每组真实 reset 按钮点击；实际鼠标先点 D 再 Ctrl 点 A，结果是 DOM 顺序 A,D。初版 reset 事件微任务读到重置前状态，改下一 animation frame 获取真实结果，最终测试通过。
