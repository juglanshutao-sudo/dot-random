# P728 西姆松投影线
需求：几何教学与竞赛中的 Wallace–Simson 定理；从圆上点到三边垂足共线与逆命题，定量观察离圆后有向面积和第三点垂距。不同于 P680 九点圆及 P712 内外切圆，不计算三角形切圆。
- https://people.math.wisc.edu/~jwrobbin/461dir/simson.pdf#page=1 — 高校讲义，充要条件。
- https://www.cs.dartmouth.edu/doug/SimsonLive.html — 高校交互教学示例。
- https://mathworld.wolfram.com/SimsonLine.html — Wallace–Simson 及其逆命题。
实现：外心由向量线性方程求得；P=O+qR(cosθ,sinθ)，D/E/F分别投影到无限直线 BC/CA/AB。最长垂足线段作为稳定基线，第三点垂距=2|K_DEF|/|最长边|。与有向面积恒等式 K_DEF/K_ABC=(1−q²)/4 对照。近退化相对叉积≤1e−8×最长边²时拒绝；有限浮点数值。
V0 无实现实际红测；V1 576组姿态及退化；V2 独立鞋带面积和外接圆半径验证780组；V3 真 Chromium 两视口、三类三角形、多角度离圆/回圆和退化。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
