# P251 舍入边界实验室
探索：同向规则的精确十进制与常见Number缩放舍入是否一致？五规则 half-away, half-even, half-positive（Math.round 半向+∞）, floor, ceil。整数、小数各最多30位，保留0–10位。BigInt余数比较2r与分母，浮点路线 Number(s)×10^p 后采用同方向规则，结果整数转BigInt显示已舍入值（不引入第二次除法误差）。负零合并为0。不推断所有软件算法，不涉及金融建议。
## 实验
4精度[0,1,2,4]×6数量级×5族(tie-a/tie-b/near-below/near-above/exact)×2符号×5规则=1200原始条目。个别重复保留（精度0时tie-a和tie-b同构等）不称独立样本。真实JSON及分布输出；独立Python Decimal精度100核验精确结果、显示单位和误差全1200。样本不推广普遍频率，不能当时间性能benchmark。
## 核实参照
- [ECMAScript Math.round](https://tc39.es/ecma262/#sec-math.round)：半向正和Number规则，不能与半远离0混同。
- [Python Decimal rounding modes](https://docs.python.org/3/library/decimal.html#rounding-modes)：精确十进制及舍入规则真实编程需求。
- [Floating-point limitations](https://docs.python.org/3/tutorial/floatingpoint.html)：二进制表示与实际误差边界。
## V0–V3
V0五组先写测试失败；V1独立精确/浮点模型、1200原始实验与Decimal真值；V2交互与分布和原始数据导出；V3真实Chrome反例、同方向负半点、长数双宽、JSON导出、非法。
复现 node build.cjs; node --test model.test.cjs; node experiment.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者测试非独评。
