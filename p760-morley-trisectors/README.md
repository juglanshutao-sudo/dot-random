# P760 莫雷三等分
需求：几何教学与竞赛中莫雷三等分定理的直观构造，P744 Steiner 椭圆及 P728 西姆松垂足与本题不同。
- https://www.math.mun.ca/~drideout/morley.pdf#page=1 — 高校讲义定理和三角证明。
- https://www.cambridge.org/core/journals/edinburgh-mathematical-notes/article/an-elementary-proof-of-morleys-trisector-theorem/C1A701BA64672C4EC879CA7BEE2D87AD — 数学论文，邻边三等分射线定义。
- https://www.maplesoft.com/support/help/maple/view.aspx?cid=949&path=MathApps%2FMorleysTrisectorTheorem — 教学演示及边长8R sin(A/3)sin(B/3)sin(C/3)。
实现：用 atan2(det,dot) 有向夹角，旋转邻边单位向量三分之一；分别 AB/BC/CA 两端向内射线交点为 D/E/F，检查正向参数。计算等边三角三边、三个内角及相对极差，与理论边长独立对照。坐标±100，叉积相对最长边²≤1e−8、最小角<1e−6弧度或理论边长极小时拒绝数值近退化。只作数值验证非数学证明。
V0 模型缺失实际红测；V1 多种形状、顺逆时针、细长及退化；V2 1000随机三角形独立余弦/正弦定理交点距离复核；V3 真实Chromium双尺寸预设、输入和SVG。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
