# P202 围栏巡检台
有限物理行顶层fenced code定位器。规则参考 CommonMark：3+匹配符，0–3列缩进(tab 4列位)，结束长度>=开头、尾仅空白；backtick信息串禁止backtick。不同/短/带文字/深缩进围栏在已开围栏内是内容，警示非错误。EOF隐式关闭合法。无完整Markdown语法、不追踪列表/引用/HTML块等容器或优先级，只诊断物理行。最大100000字符，明细200项截断。
## 需求与核实参照
- [CommonMark 0.31.2 fenced blocks](https://spec.commonmark.org/0.31.2/#fenced-code-blocks)：精确围栏语法和EOF。
- [GFM fenced code blocks](https://github.github.com/gfm/#fenced-code-blocks)：真实文档平台的围栏规则。
- [GitHub code blocks docs](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-and-highlighting-code-blocks)：实际作者用长围栏包含短围栏的需求。
## V0–V3
V0测试先行缺失模型；V1有限扫描器；V2匹配分组及提示；V3真实浏览器错配/正确长围栏/EOF/清空/双尺寸离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。
