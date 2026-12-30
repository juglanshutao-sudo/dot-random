# P412 数字口音图谱
原生Intl.NumberFormat decimal与formatToParts，七固定locale、group布尔、小数位0–6。ASCII普通十进制≤10^9，最多6小数，显式先转换Number（binary64）；不是任意精度、locale解析、货币/汇率。展示真实locale数据、数字系统、每个片的Unicode码点（含空白方向符号），原生格式会随ICU变化。
## 核实资料/需求
- [ECMA402](https://tc39.es/ecma402/2025/)：Intl规范格式及分片。
- [MDN formatToParts](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatToParts)：实际本地化UI生成需求。
- [MDN NumberFormat options](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat)：分组及小数位。
## V0–V3
V0红测、V1严格输入/原生格式、V2码点与locale对照、V3真Chrome印度/德国分组、零符号、长数与两宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
