# 凹角切片实证 P199
10个原创整数简单多边形（4凸6凹），每形2个锚点×两个方向共40样本。统一方向，从指定首顶点朴素扇分，与严格凸耳（其它点不在闭三角形中）迭代剪耳比较。拒绝重复、自交、非相邻接触、相邻三点共线、剪切退化；无孔洞。
独立oracle：原多边形及每三角形以鞋带整数面积、有向非正向/零判定；在[0,30]²用0.5步幅、0.25偏置的3600点采样，四倍整数奇偶射线判内，若落原边界或任一方法的任一三角片边界则共同排除；记录内部未覆盖/重叠及外部覆盖样本。两法使用同一有效采样掩码；不可把抽样当连续完整证明；有符号面积可掩盖重叠，不比较墙钟速度。
- [David Eberly 耳切](https://www.geometrictools.com/Documentation/TriangulationByEarClipping.pdf) 简单多边形和耳判据。
- [UCI Geometry Junkyard](https://ics.uci.edu/~eppstein/junkyard/godfried.toussaint.html) 两耳定理、扇分凸多边形。
- [O'Rourke 相关定理与说明](https://www.cut-the-knot.org/Curriculum/Geometry/TriangulationDual.shtml) 耳、对角线、三角剖分应用。
V0先红样本和拒绝；V1精确耳切/扇分及独立oracle；V2双图与导出；V3真实两宽浏览器/CSV核对。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。完整坐标、三角片和统计 evidence/experiment.json/CSV。无外部素材。

实测耳切覆盖/面积/非正向异常均0；扇形覆盖异常 22，面积异常 22，非正向 22。
