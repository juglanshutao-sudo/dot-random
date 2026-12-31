# 文本框字符长度观察台 P732 v0.1.0

字符计数器如果按可见字数而非 UTF-16，会与浏览器 maxlength 不一致；P539 文字尺寸不同，本项只测原生长度约束和用户/脚本输入。

一个 😀 占两个 UTF-16 码元，一个组合字或 ZWJ 家庭图标可含多个码元。浏览器 maxlength 以 UTF-16 为单位；用户编辑与脚本赋值的有效性条件不同。实际输入/降低上限均作原生实测，不替代服务端验证。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/textarea
- https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#attr-fe-maxlength
- https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/tooLong

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[公开需求：maxlength 与 Emoji 字数差异](https://stackoverflow.com/questions/47320144/different-browsers-allow-different-amounts-of-emoji-characters-in-a-maxlength-fi)，历史浏览器报告不作为当前通用结论。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 50 条实际记录，10 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
另外实测用户先输入 A😀B（4码元）再将上限从8降到3时 tooLong=true；相同文本由脚本赋值时 tooLong=false。原生键盘 insert_text 并非 JS value 赋值，分支明确记录。
