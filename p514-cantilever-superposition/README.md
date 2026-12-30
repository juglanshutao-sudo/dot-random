# 悬臂端载叠加曲线 P514
直接打开 index.html。Euler–Bernoulli 常EI 理想悬臂，带符号端力F与端弯矩M解析叠加；与既有网格梁/简支梁/屈曲谱不同，专门研究两种端载荷抵消、合弹性线和曲率零点。
- Illinois [Deflection Beams](https://courses.physics.illinois.edu/tam251/su2021/TAM251_Chapter12_DeflectionBeams_prelecture_Johnson.pdf#page=9) 真实端力端矩叠加教学。
- Purdue [Week08 notes](https://www.purdue.edu/freeform/me323/wp-content/uploads/sites/2/2022/03/week08-notes.pdf#page=12) 端矩叠加例题。
- Memphis [Beam deflections and slopes](https://www.ce.memphis.edu/4122/notes/pdfs/beam_deflections_and_slopes.pdf#page=1) 表格闭式系数。
- MIT [Combined end load and moment](https://ocw.mit.edu/courses/1-101-introduction-to-civil-and-environmental-engineering-design-i-fall-2006/6013a68ac184f3f0bbf0fce6fd135346_classex.pdf#page=3) 端载叠加示意。
L=.1–2m，E=1–250 GPa，I=1e3–1e8 mm⁴，F/M±100 N,Nm；x右、y向上、M逆时针为正，EI=N m²=E[GPa]I[mm⁴]×.001。EIy''=F(L−x)+M。内部曲率零点 x=L+M/F 严格位于(0,L)才绘制；全部曲率为0（F=M=0）无唯一点。挠度极值解析取 y'=0 或端点，转角极值 y''=0 或端点。max|y|/L≤.05 且 max|θ|≤.1 只是模型提示，不保证材料或实际梁安全。无实际设备设计或承载评估。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
