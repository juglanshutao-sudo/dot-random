# P864 树上定额独立选点

恰选 k 个互不相邻顶点，使总权最大：树 DP 卷积 + 见证。直接双击 index.html，全离线，无依赖。

## 范围及需求
与 P624 不限数量不同。状态按选根/不选根与恰选数量 j，合并子树需枚举数量拆分；无效状态null，不允许将负值或不可达替换成0。小规模保留完整见证，状态转移上界O(nk²)，复制见证另有开销。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/IntractabilityIII-2x2.pdf —— 树独立集特例教学
- https://courses.grainger.illinois.edu/cs374al1/fa2026/lectures/tree-dynamic-programming.html —— 树DP选与不选
- https://www.cs.cmu.edu/~15451-f24/lectures/lecture09-slides.pdf —— 树最大权独立集

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：六点树，恰选3

作者自验不能代替独立评审。
