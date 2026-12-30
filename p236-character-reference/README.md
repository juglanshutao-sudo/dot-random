# P236 字符引用翻译台
有限HTML data文本上下文，编码五个特殊字符；解码支持明确16个常用命名（区分大小写）及有分号的十/十六进制数字引用，原始未配对&拒绝，不完整或未知命名拒绝。数字0、代理项、超Unicode上限→U+FFFD，C1映射表、控制/非字符保留但诊断。原始NUL/CR/孤立代理项拒绝，文本框规范化换行。只做一次解码，不作为HTML sanitizer、属性/脚本/CSS/URL上下文转义。DOMParser只在尖括号转义后固定文本模板比较textContent，不插入原始/解码HTML，不执行/发起请求。最大50000 UTF16单元。
## 需求与核实参照
- [WHATWG HTML parsing numeric reference state](https://html.spec.whatwg.org/multipage/parsing.html#numeric-character-reference-end-state)：实际非法码点和C1替代。
- [WHATWG HTML named references](https://html.spec.whatwg.org/multipage/named-characters.html)：16常用命名映射，非完整表。
- [MDN DOMParser](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser/parseFromString)：真实解析接口及不能将外部数据当安全HTML的边界。
## V0–V3
V0五组先写失败测试；V1有限单次编解码、非法码点处理；V2安全文字模板DOMParser对照及诊断；V3真实Chrome边界、编码与解码、无原始HTML执行、长串双宽、离线。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
