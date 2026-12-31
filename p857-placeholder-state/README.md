# 占位符与默认值状态台 P857 v0.1.0

浮动标签样式常依赖 :placeholder-shown；默认值属性、dirty value flag 和用户实际输入可能不同。P793 :empty 不适用原生 input，本项测原生状态序列。

占位显示取决于当前值而非默认值；初始未dirty时属性改变可以改当前值，脚本value赋值或用户编辑后属性改变通常只改默认值；reset 恢复默认值与 pristine。用原生 selector 与计算背景每一步验证，dirty flag 只按行为推断。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/:placeholder-shown
- https://html.spec.whatwg.org/multipage/input.html#the-input-element
- https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultValue

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：浮动标签控件的 placeholder-shown 状态](https://stackoverflow.com/questions/67863963/how-to-make-a-outlined-input-with-floating-label-with-custom-css)与[默认值和清空状态异常](https://stackoverflow.com/questions/51675377/css-material-desgin-like-input-with-default-value-doesnt-go-back-to-original-st)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 66 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
三种 placeholder 属性状态，十一阶段真实脚本、用户 fill、reset 与 defaultValue 操作逐一核验。当前空字符串 placeholder 属性仍匹配（有属性但无值文本），移除属性不匹配。在 defaultValue=SEED 而当前值空的 dirty 状态仍匹配；内部 dirty flag 仅依据变化序列推断，未伪称直接读取。
