# P377 合并单元格照相台
限定单tbody、正整数span、完整矩形槽位、每行列锚点至少一项。不执行用户HTML；JSON形状生成安全原生表，固定列60/行40实际DOM矩形对照。无自动表布局、rowspan=0或浏览器错误修复。
## 需求与核实来源
- [WHATWG HTML table processing](https://html.spec.whatwg.org/multipage/tables.html)：规范槽位锚点与模型错误。
- [MDN td](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/td)：真实合并数据表需求。
- [MDN table basics](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/HTML_table_basics)：多行多列单元使用。
## V0–V3
V0红测、V1槽位模型/拒冲突、V2原生表两层视图、V3实际表矩形、最大12x12、双宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
