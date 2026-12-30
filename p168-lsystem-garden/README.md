# 语法枝叶室 P168
双击 index.html。确定性上下文无关L-system，并行替换；每行单字母=合法字符字符串（允许空替换），公理与每规则局部括号平衡，F/f移动绘制/仅移动，+/-转向，[]保存/恢复，其他ASCII字母仅参与重写。最多8规则/80字符替换/0–8迭代/40000展开字符/12000绘图线段；超界明确拒绝。二维海龟初朝上，屏幕+顺时针，分支深度控制色与线宽，SVG包围自动缩放。三原创语法/配色可编辑。艺术模型不表示真实植物形态发生。
## 核实参照及需求
- [Prusinkiewicz et al. Developmental Models of Herbaceous Plants](https://algorithmicbotany.org/papers/developmental.sig1988.pdf)：真实研究并行语法/海龟植物建模动机。
- [L-systems from Theory to Visual Models](https://www.algorithmicbotany.org/papers/sigcourse.2003/2-1-lsystems.pdf)：确定性、分支栈的定义。
- [The Use of Positional Information in the Modeling of Plants](https://www.algorithmicbotany.org/papers/positional.sig2001.html)：真实交互程序植物图形控制需求；未复制论文模型。
## 迭代
V0 规则解析、并行替换、海龟栈、长度上限和原创样式Node测试；V1 SVG适配预览；V2 编辑语法、参数、错误/失效和导出；V3 真实浏览三样式、原创自定义几何SVG路径数/解析、坏括号和增长上限、空值、1440/320离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
