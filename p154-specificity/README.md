# P154 选择器三栏秤
有限CSS specificity教学计算，输入每行一个复杂选择器（2000字符/80行/30000字符）。限定ASCII标识符（可单前导-，不支持CSS转义或命名空间）；类型、*、ID、类、属性存在/比较（=、~=、|=、^=、$=、*=，不支持i/s标志与字符串转义），空格/>/+/~组合符；有限静态伪类白名单见model.js，::before/after/first-line/first-letter/marker/selection/placeholder仅最后出现；拒绝旧单冒号伪元素、nth-*等其他函数、顶级逗号列表/注释。:is/:not/:has取支持且有效的参数选择器整体三元组最高值，:where零但仍检查语法。严格参数列表而非CSS forgiving列表，任何不支持项拒绝；:has支持相对选择器、禁止嵌套自身、参数内不支持伪元素。最多12层函数，比较按三元组字典序。不执行/匹配用户选择器或真实网页；层叠优先级还受来源、重要性、层、作用域、内联、顺序等影响。
## 需求及三参照
- [W3C Selectors Level4](https://www.w3.org/TR/selectors-4/) 三元组计数及四函数规格。
- [MDN specificity](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Specificity) 常见容易混淆的函数优先级与开发者需求。
- [W3C Cascade Level5](https://www.w3.org/TR/css-cascade-5/) 层叠排序不止specificity，限定工具范围。
## V0–V3
V0 先写基本/函数/嵌套/拒绝/字典序测试；V1有限递归语法；V2三栏及有效项排序、逐条错误；V3 Chromium真实选择器文本输入、三栏数值、错误、手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
