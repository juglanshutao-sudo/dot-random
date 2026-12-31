# P712 内外切圆
需求：从三条边及延长线切点、垂距、面积分解理解内外切圆；高校几何课和数学竞赛讲义具有明确教学场景。不同于 P248 圆反演、P584 Soddy 圆互切、P680 九点圆。
- https://cs.clarku.edu/~djoyce/java/elements/bookIV/propIV4.html — 欧几里得内外切圆与面积分解。
- https://faculty.evansville.edu/ck6/encyclopedia/part1.html — 内心及外心关系、半径倒数关系。
- https://mathworld.wolfram.com/Exradius.html — 外半径及半周长公式。
- https://circles.math.ucla.edu/circles/lib/data/Handout-3810-3450.pdf#page=2 — 教学内切圆面积关系。
坐标三角形用面积叉积、边长加权坐标和面积/半周长计算；每个圆心到三条无限直线的实际垂距独立数值检验。K=√(r·rA·rB·rC)，1/r=Σ1/r外，Heron 面积独立计算。有限坐标范围±100；面积≤1e−10×最长边²或最小半周长差≤1e−12×最长边时保守拒绝，避免数值病态。非无限精度。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。

## 可复核阶段
V0：隔离的无核心实现夹具执行当前验收测试，确定会失败（回溯构造，非先前历史日志）；V1：核心模型验收；V2：规则、几何或独立数值验证；V3：真实 Chromium 禁外网，分别1440/320宽度交互、无横溢和脚本异常、截图。各阶段输出见 evidence/。
