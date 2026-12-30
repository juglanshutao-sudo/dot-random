# P267 浮点求和对照室
探索假设：补偿或pairwise是否在所有顺序与数量级下胜出？真实JS binary64运算，Naive从0项项加（n加），Kahan每项1加3减，Pairwise递归二分n−1加。输入十进制固定/指数±100，1–2048项，各整数小数≤30位，保证有限规模。精确十进制独立BigInt分母10^p；实际Number位解为2^-1074整数单位精确有理数，严格据此计算每算法的有符号误差和最小绝对误差（可并列），不混同十进制转换误差。Kahan可失败，明确反例 1e16,1,-1e16。
## 实验
12种子×5族(cancel,positive,decimal,mixed,wide)×3顺序(original/small-first/large-first)共180组36项数据。LCG固定，组内同元素、绝对值排序稳定；各族零误差数、最小绝对误差数（含并列）及加减操作数，不等同耗时；不推广普适概率。保存全原始JSON，Python Fraction分别对原始十进制与实际float精确求和，独立重放各算法及计数全部验证。
## 需求和核实参照
- [Stanford floating-point notes](https://graphics.stanford.edu/courses/cs205a-13-fall/assets/notes/chapter1.pdf#page=10)：naive、pairwise、Kahan误差和代价。
- [Python floating point tutorial](https://docs.python.org/3/tutorial/floatingpoint.html)：实际输入舍入与有限精度。
- [Python Fraction](https://docs.python.org/3/library/fractions.html)：用float精确比例作独立oracle，与十进制字符串不同。
- [CMU compensated summation](https://www.math.cmu.edu/~gautam/c/2024-387/notes/code/compensated-summation.html)：实际取消/顺序和求和选择的教学需求。
## V0–V3
V0五组先写失败测试；V1真实三算法与dyadic真值、实验数据及Python重放；V2用户输入和误差分布；V3真实Chrome反例/改进/转换差/导出/长有理数双宽及非法。
复现 node build.cjs; node --test model.test.cjs; node experiment.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测非独评。
