# 空元素选择器诊断台 P793 v0.1.0

渲染空状态常用 :empty 却可能被格式化产生的空白阻断；原生 selector 匹配与计算样式测量。

本 Chromium 中空白文本节点阻止 :empty（非空字符串）；注释和零长度文本不阻止；即使隐藏子元素也阻止。生成的伪元素不计为子节点。规范版本与浏览器支持可能不同，本实验只报告实际运行。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/:empty
- https://drafts.csswg.org/selectors/#empty-pseudo
- https://developer.mozilla.org/en-US/docs/Web/API/Element/matches

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：空白节点导致 CSS :empty 无法隐藏空错误消息](https://stackoverflow.com/questions/18313689/empty-selector-not-working-in-css)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 32 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
Selectors Level 4 文本中的可忽略文档空白与当前实现之间可能有差异；本实验明确报告本次浏览器版本遇到实际非零空格及换行时不匹配，注释与零长度文本匹配。
