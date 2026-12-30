# P138 篇章骨架
有限本地Markdown标题/目录检查，不与文献查重或表格整形混淆。扫描无缩进ATX（1–6个#后空白或行尾），关闭#序列按空白边界处理，原文内联不解析。支持常见0–3空格的反引号/波浪线代码围栏（匹配字符及长度）、独立HTML注释；未闭合给出提示并忽略其后文本。原始HTML行警告而非完整block解析，可能Setext下划线/分隔线仅提示。忽略缩进/引用/列表容器内显式标识，复杂容器与HTML上下文不保证准确。≤200000字符。标题父行通过低一级以上的最近栈祖先确定；向下跳级、首个非H1、空标题、忽略大小写及连续空白的重复标题、多H1均为人工提示，不声称违规。导出含实际行号的纯文本大纲，不猜测渲染器slug/链接。
## 需求及三依据
- [CommonMark ATX/fenced code](https://spec.commonmark.org/current/) 标题语法和代码围栏边界，本文限定子集。
- [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) 标题目录用于文档导航。
- [W3C WAI headings](https://www.w3.org/WAI/tutorials/page-structure/headings/) 嵌套等级提高结构理解，向上闭合可跨等级。
## V0–V3
V0 先测试层级/围栏/重复/空及Setext提示；V1限定ATX扫描与父行；V2目录、告警、TXT导出；V3实际Chromium例题、错误层级、导出、失效/手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
