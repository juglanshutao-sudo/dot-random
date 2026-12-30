# P156 公式配对仪
有限静态LaTeX数学源码配对检查。≤100000字符，CRLF/CR转LF供行列定位（UTF16码元列）。默认类别码假设，扫描控制字母命令或单控制符号，未转义%至行尾忽略，%控制符号不注释。结构检查嵌套花括号、字面连续ASCII环境名，常见定界符的left/right（左右定界符可不同/不可见点），middle需同级left，big系列消耗其定界符，不强制配对；数学\(\)、\[\]、$/$$简化配对。普通非转义可见( ) [ ]单独作警告（有效区间记号亦可提示）。检查已知对齐环境中left/right跨越&/双反斜杠提示；不模拟TeX盒子/数学模式规则。遇到列明宏定义、catcode、input/include、verb或verbatim等停止分析，剩余未检查且不判断栈未闭合；其他命令不展开。宏参数、活动字符和包自定义环境可能令静态结果与编译不同。不执行/加载/读外部文件，不证明可编译。JSON报告。
## 公开需求及三依据
- [LaTeX2e Sources](https://latex-project.org/help/documentation/source2e.pdf#page=847) begin/end环境匹配机制。
- [Overleaf Brackets and Parentheses](https://www.overleaf.com/learn/latex/Brackets_and_Parentheses) left/right配对、不可见定界符、对齐行列限制。
- [Overleaf How TeX macros work](https://www.overleaf.com/learn/latex/How_TeX_macros_actually_work%3A_Part_1) 类别码与命令机制，说明静态子集边界。
## V0–V3
V0 先测不同/不可见定界符、注释、结构失败、区间提醒、逐字/对齐边界；V1有限token扫描和栈；V2配对计数、行列诊断及JSON；V3 Chromium真实源码输入/错误/停止/报告导出、手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
