# P409 表宽内容探针
限定2×3普通表无spans，指定W，首列C、其他未设，零border/spacing/padding。fixed均分剩余，auto原生布局宽度与内容scrollWidth实测，不伪称auto算法。真实局部滚动与省略。与P377跨格不同。
## 核实资料/需求
- [MDN table-layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/table-layout)：真实内容溢出与fixed/auto选择。
- [CSS2 Tables](https://www.w3.org/TR/CSS2/tables.html)：固定表宽和auto约束。
- [MDN scrollWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollWidth)：实际内容水平溢出度量。
## V0–V3
红测、固定宽度公式、原生布局双表、实际Chrome边界/ellipsis/两宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
