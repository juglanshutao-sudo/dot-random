# Unicode集合表单校验台 P828 v0.1.0

表单 Unicode 姓名/代码约束可能误用旧正则语法；P716 email 模式检查不同，本项专测 UnicodeSets 交集、差集、无效模式忽略。

pattern 按整值匹配，现代 HTML 隐式使用 v flag；交集保留两个集合共同字符，差集删去右侧集合。无效模式在当前 Chromium 被忽略；空值独立由 required 检查。仅合成文本，本地不发送。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_class
- https://html.spec.whatwg.org/multipage/input.html#the-pattern-attribute

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[Chromium HTML pattern v flag 迁移意图](https://groups.google.com/a/chromium.org/g/blink-dev/c/gIyvMw0n2qw)与[开发者公开问题：pattern 原正则突然失效](https://stackoverflow.com/questions/78497430/issue-using-regex-pattern-in-html-pattern-attribute)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 176 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
独立有限 fixture 集合表与 native validity 对照，明确 Greek script ∩ Letter、Letter − ASCII、[a-z] − 元音的各个合成输入；combining mark 不等同于 Letter。空值、必填与故意非法模式分支也实测，实际 Playwright fill 触发输入事件。
