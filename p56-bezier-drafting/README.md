# 曲线手稿室 P56
离线双击 index.html。多段三次 Bézier（最多8段），编辑控制点、观测 t 与 de Casteljau 插值、切线/一阶导/曲率/弧长、精确分段及追加删除、共享锚点镜等长手柄（局部同参数的 C¹ 当导数相等），导出原生 SVG C 路径。所有坐标受画布范围限制，零速曲率/切向不定义；弧长用每段256条弦长近似。非CAD精密拟合，不保证 G2/拓扑。
## V0–V3
V0 实现 de Casteljau、导数、曲率及弧长，Node已知直线及退化点；V1 共享锚点、分段101点几何一致性、C¹诊断与标准 SVG 路径；V2 增加拖拽、数值输入、镜等长、追加删除、撤销和观察参数；V3 打包自包含HTML，真实 Chromium 拖、改、精确切分、导出解析、移动端宽度验证（作者自测）。
## 核实依据
- [W3C SVG2 Paths](https://www.w3.org/TR/SVG2/paths.html) C曲线命令所需两控制点与终点。
- [Michigan Tech Derivatives of a Bézier Curve](https://pages.mtu.edu/~shene/COURSES/cs3621/NOTES/spline/bezier-der.html) 一阶导相邻控制点差与 de Casteljau。
- [Farin/Hansford CAGD Chapter 3](https://www.farinhansford.com/books/essentials-cagd/slides/chap3.pdf) 切分与导数相关几何解释。
- [MDN SVG Paths](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Paths) 真实路径编辑工作流及 C、S 控制点表示。
- 真实需求证据：[Inkscape Inbox #1459](https://gitlab.com/inkscape/inbox/-/issues/1459) 用户要求手柄坐标精确输入（部分对称路径需多位精度）；[Node Tool Rework !6492](https://gitlab.com/inkscape/inkscape/-/merge_requests/6492) 真实手柄等长联动工作流。此项目提供坐标控制和一次镜等长，不声称解决 Inkscape 本身。
复现：python build.py；node --test test.cjs；CHROME_BIN=<Chromium executable> python browser_test.py。

V3 首次 Node 测试在断言变量被局部同名数组遮挡处失败，修正测试局部命名后复跑3/3；保留原日志（不是产品功能故障）。
