# P808 拿破仑重心三角
需求：公开几何教学与探索，P760 莫雷由内角三等分线产生等边，本题由外/内等边三角重心产生，P744 椭圆亦不同。
- https://mathworld.wolfram.com/NapoleonsTheorem.html — 外拿破仑三角定理。
- https://nrich.maths.org/problems/napoleons-theorem — 剑桥数学公开互动课堂与证明。
- https://www.cut-the-knot.org/Curriculum/Geometry/NapoleonProperties.shtml — 内外三角共同重心及属性。
根据有向叉积确定统一外/内方向，边顶点用中点±√3/2倍垂直边向量，重心三顶点均值。外/内边长等式、共享原重心、面积差关系均数值核对；内构造可在原三角等边时塌为点，明确显示；共线/重合/近退化不计算。有限数值演示非证明。
V0 无核心实际红测；V1 原三角形类型、内外等边及退化；V2 1200随机样本独立外内方向和等距/面积差检验；V3 真实双尺寸 Chromium 预设、内外切换和退化。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
