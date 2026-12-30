# P252 相对链接核对簿
离线虚拟根路径清单，一行一条简单Markdown链接/图片，非通用Markdown解析器。不访问真实文件，不打开URL。当前文档及清单为根下规范非路径转义文件名，大小写敏感、空格/百分号保留；目标分离fragment再query，路径逐段UTF8百分号解码一次，处理.与..，根逃逸、编码分隔符、控制符、非法百分号拒绝；外部/绝对路径跳过，目录不支持，不验证锚点/查询内容。仅校验虚拟清单中的文件存在性，输出JSON。清单1000项、链接500行、每框100k、每路径2000字符。
## 需求与核实参照
- [RFC3986](https://www.rfc-editor.org/rfc/rfc3986.html)：相对引用、组件拆分、百分号编码与点段。
- [CommonMark link syntax](https://spec.commonmark.org/0.31.2/#links)：明确有限单行语法与完整版边界。
- [GitHub Relative Links](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#relative-links)：实际文档跨目录链接需求。
## V0–V3
V0五组测试先写失败；V1虚拟文件解析/单行识别；V2表单、分类及导出；V3真实Chrome拆查询片段、百分号单次解码、遍历拒绝、导出/长路径双宽及旧导出失效。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
