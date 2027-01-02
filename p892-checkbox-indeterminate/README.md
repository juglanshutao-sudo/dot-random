# P892 半选状态机 · HTML 复选框原生行为

双击 `index.html` 离线打开。使用表单内真实 input[type=checkbox]，直接点击/键盘操作或通过按钮切换 defaultChecked、checked、indeterminate，模拟/取消点击、reset、disabled。观察实际 FormData 和事件时间线。dirty checkedness 没有直接 DOM 接口；通过 cloneNode 复制并改变克隆默认值来推断，不修改原控件。取消点击时预测状态不武断推定 dirty 值。

## 需求及依据
真实开发困惑：[WHATWG #6578](https://github.com/whatwg/html/issues/6578) 讨论半选是 HTML 属性还是 JS 状态和提交、辅助技术语义。这个实验面向组件库控件状态调试，不模拟网站登录或提交真实数据。
- [WHATWG HTML input](https://html.spec.whatwg.org/multipage/input.html) 规定 dirty checkedness、克隆、reset、pre-activation 及 canceled activation。
- [WHATWG Form control infrastructure](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constructing-the-entry-list) 规定 checkbox checkedness 和 disabled 控制提交。
- [MDN indeterminate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/indeterminate) 和 [MDN checked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/checked) 展示 API 区别。
本项目不同于仅做全选演示：同时展示 HTML 默认状态、当前值、半选、克隆推断 dirty 标记、提交条目及真实事件顺序。无网络提交。

## 验证
- `node model-test.cjs` 7 个规范模型状态转换固定用例，V0 红测、V1 通过。
- `python browser-test.py` 可指定 CHROMIUM_EXECUTABLE，包含实际 FormData、default/current dirty 关系、半选保留、取消激活、disabled 及原生键盘测试；保存桌面与320px截图。
- V2 静态检查通过，原生 Chromium 启动受限，V3 真浏览器与窄屏验收未执行。当前模型结果不能证明浏览器原生行为。
