# P411 行距继承实验室
CSS父 line-height number k vs k em vs P*k px，父字号P、子字号C，number继承因子（C*k），length继承计算长度（P*k），子三行固定ASCII同字体nowrap、br，无padding/border/混合inline或替换元素。真实getComputedStyle与实际bbox三行高度，0.08px容差。非任意字体测量、排版质量或耗时结论。
## 核实需求及参照
- [MDN line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)：现实length与number继承导致布局差异。
- [CSS2 visual rendering](https://www.w3.org/TR/CSS2/visudet.html)：行高与strut及同一字号行盒。
- [MDN getBoundingClientRect](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)：真实测量。
## V0–V3
V0红测；V1公式；V2三原生比较；V3真实浏览器72组（2 viewport×3父字号×3子字号×4因子）×3模式，共216测量。raw evidence/experiment.json.gz + 原SHA，独立Python对真实输出计算规范公式。
PASS 72 actual DOM groups ×3 independently computed CSS reference; max abs error 0.03750000px; number vs em height difference range -165.000000..270.000000px; distinct 72/72

复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py; python oracle.py。作者自测。
v0.1.1 独评报告分数字号P20.583 C27.756 k2.264导致浏览器内部量化使某组0.081252px误差超过0.08px容差。将父/子字号明确限制10–48px整数（与UI原step=1和原实验条件一致），因子仍允许.75–2.5；保留拒绝分数字号红测及实际浏览器同输入拒绝验证。
