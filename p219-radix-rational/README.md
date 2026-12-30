# P219 循环小数试验室
探索假设：Number逐位算法在有限32小数位与精确有理数长除法完全一致？使用BigInt约分、余数映射证实有限/重复；64位内未找到周期，标记截断而非无限非循环。输入符号整数、固定小数、整数/正整数，各部分30位上限，目标基数2–36。对比浮点Number(n)/Number(d)整数部分（先将已舍入的Number整数值转BigInt，再准确显示基数）和逐位乘基数floor所得实际32位固定前缀；不称 Number.toString 的最短舍入算法。数字零补齐使有限表示可公平比较。
## 实验与需求
6个基数[2,3,8,10,16,36]，每基数分母2至40，两个分子1/d、(d−1)/d，另6特殊输入；504共计，含相同1/2与若干重复，固定分布不泛化。逐项保存原始JSON和分类计数；独立Python Fraction逆构有限/周期分数、截断区间及固定32前缀floor验证全部504。Number差异仅对该逐位算法与该样本，不是速度测试。
- [Rutgers mathematical reasoning](https://www.math.rutgers.edu/images/faculty-resources/woodward_chris/logic.pdf#page=75)：任意b进制有理数周期余数原理。
- [Python floating-point tutorial](https://docs.python.org/3/tutorial/floatingpoint.html)：0.1 二进制不可精确及计算误差现实需求。
- [Python fractions](https://docs.python.org/3/library/fractions.html)：独立有理数核对，实际精确与浮点输入差别。
- [ECMAScript BigInt](https://tc39.es/ecma262/#sec-bigint-objects)：大整数及基数表示。
## V0–V3
V0五组先写测试失败；V1精确/近似模型、定量实验JSON及Fraction独立数学核对；V2交互输入/分类/差异分布和原数据导出；V3真实浏览器周期、截断、大整数反例、非法、JSON完全一致、1440/320离线。
复现 node build.cjs; node --test model.test.cjs; node experiment.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测，待独评。

## v0.1.1 独评修复
独评发现 Number 的 toString(base) 可能采用短表示或科学计数法，整数判等应比较已舍入 Number 的实际整数值。改用 BigInt(Math.floor(Number值)).toString(base)，保留旧数据及新测试先红后绿，重新运行全部504原始数据、Fraction oracle、浏览器。

## v0.1.2 独评修复
长Number整数状态文字在320px横溢，修正长数字换行与输入宽边界，并新增2^60三进制及30位整数二进制真实移动浏览器边界复验。数学算法和实验数据未变。
