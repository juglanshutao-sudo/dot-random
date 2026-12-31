# 薄壁开口扭转：Saint-Venant 近似

矩形中线薄壁的纵向理想缝口与闭合极限对照。

双击 index.html，无联网依赖。

## 原理与范围
开口薄壁 J≈Σlᵢtᵢ³/3；矩形中线周长 P=2(1+H)，均匀壁厚 J开≈Pt³/3。闭口单室 Bredt 近似 J闭≈4H²t/P。另对单个孤立矩形采用 Saint-Venant 奇数项级数，仅用作各段薄片近似误差参考。

中线宽归一为1，理想无穷小纵向裂缝不改变壁长但破坏闭合剪流；均质线弹性、自由翘曲、薄壁、纯扭转。不处理裂缝端应力、局部连接、翘曲约束或真实结构设计。孤立矩形级数不等同于连接开口截面精确解。曲线为 log₁₀(归一J)，同尺度。

## 需求依据
UT Austin、MIT 与 Texas A&M 的材料/结构课堂区分开口条片 t³ 规律与闭合面积剪流，防止误用闭口公式。

## 参考
- [UT Austin open section pure torsion](https://fsel.engr.utexas.edu/pdfs/Widianto-MS-2003.pdf)
- [MIT closed vs open torsion](https://ocw.mit.edu/courses/1-571-structural-analysis-and-control-spring-2004/54e4fa5ad6027f5e45116953cdeb9fce_connor_ch11.pdf)
- [Texas A&M open thin-wall notes](https://faculty-legacy.arch.tamu.edu/anichols/index_files/courses/ends231/notes17.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
