# 单室闭合薄壁：Bredt 剪流

矩形中线单室的均匀剪流、不同壁厚剪应力与能量。

双击 index.html，无联网依赖。

## 原理与范围
q=T/(2Aₘ)，τ=q/t，J=4Aₘ²/(∮ds/t)，θ′=T/(GJ)，U′=∮q²/(2Gt) ds=½Tθ′。

矩形中线宽归一化为1、G=1，单室闭合、薄壁、均质线弹性、自由翘曲、小变形，T 符号决定剪流方向，本图定义顺时针为正。纯课堂归一化，不为真实结构设计或安全判断。薄壁厚度取≤较小中线尺寸5%。图以沿壁周长归一化横坐标，横壁参考剪应力与沿周长剪应力均按最大绝对应力归一化；零扭矩时两线取零。线段采样只用于展示，不表示拐角局部应力。

## 需求依据
MIT 薄壁截面课程直接介绍 Bredt 剪流公式和不同壁厚引起的应力差异。

## 参考
- [MIT 闭合薄壁讲义](https://ocw.mit.edu/courses/16-20-structural-mechanics-fall-2002/a58ea050460c29f7389ff55e084521ed_ho3.pdf)
- [MIT 薄壁扭转课程](https://web.mit.edu/course/16/16.20/homepage/6_Torsion/Torsion_files/module_6_no_solutions.pdf)
- [University of Texas 闭合薄壁剪流研究](https://fsel.engr.utexas.edu/pdfs/Widianto-MS-2003.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
