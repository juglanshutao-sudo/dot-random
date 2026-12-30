# P43 引文照镜
双击 index.html。粘贴 Markdown，检查显式/折叠引用缺定义、定义重复或闲置、脚注缺定义/闲置、简单 ATX 标题锚点。可选择输入相对文档的路径名单检测名单未覆盖的路径，不访问网站或本地文件。只静态扫描，JSON 导出不含完整原稿，仍需人工复核。

## 实际需求及参考
- [CommonMark Spec](https://spec.commonmark.org/current/)：引用定义可先于或后于引用，标签规范化、代码优先级。
- [GitHub Markdown 格式说明](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)：脚注及标题锚点。
- [markdownlint MD052](https://github.com/DavidAnson/markdownlint/blob/main/doc/md052.md)：真实需求证据：显式引用必须有对应定义。
- [markdownlint](https://github.com/DavidAnson/markdownlint)：MD053 检测不必要的定义。

## 实际迭代记录
V0：引用及脚注定义收集，首轮单测 evidence/v0-unit.txt。
V1：扩充重复定义、代码忽略、ATX 重名锚点、路径名单与新增回归，evidence/v1-unit.txt。
V2：双栏文本工作台、行号诊断、可下载报告与标题索引。
V3：真实 Chromium 下载报告、有效输入、390px 窄屏检查。
范围非完整语法解析：单行简单定义/链接/脚注、ATX 标题、不完整的 escape/inline code 处理；嵌套引用、多行链接、复杂标记、自定义 slug、HTML、缩进脚注正文与跨文件锚点不能完整核验。未定义快捷引用与普通方括号文字歧义，故不报缺定义。外部链接不请求。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。
