# P186 像素基准尺
CSS有限属性长度换算：非根子元素 font-size 与普通确定宽度 width。输入 px/rem/em/%，自设root/parent/element/containing block 数值基准，输出四种等价值与百分位示意。基准必须正数，输入可0；限制非负十进制数，不接收任意CSS。示意条超过100%截断，数值保留。近似显示六位有效数字，不考虑布局计算、边框盒、根元素font-size特例、calc、设备像素。
## 需求与核实参照
- [CSS Values and Units 4](https://www.w3.org/TR/css-values-4/)：字体相对单位和百分数基准因属性而异。
- [CSS Box Sizing 3](https://www.w3.org/TR/css-sizing-3/)：现实布局须明确包含块的可用尺寸。
- [MDN CSS length](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length)：实际作者需要相对单位做弹性排版；本工具显式显示每种基准。
## V0–V3
V0 五组测试先行；V1 属性基准模型与输入边界；V2 对照 UI；V3 实浏览器两属性切换、零基准拒绝、离线双尺寸。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
