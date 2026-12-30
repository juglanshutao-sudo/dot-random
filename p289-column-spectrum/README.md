# 铰支谱收敛
Euler理想两端铰支初始直、细长、线弹性柱无量纲特征问题 −w″=λw，w(0)=w(1)=0，λ=PL²/EI。中心二阶差分内部矩阵 N² tridiag(−1,2,−1)。最低特征对由常数/斜坡起点逆迭代（实际Thomas三对角解）取得，Rayleigh商与实际残差绝对范数≤1e−9停止；连续π²和解析离散谱4N²sin²(π/2N)独立比较。不输出真实结构承载设计或安全判断，实际缺陷、材料非线性、几何等均不含。
固定实验8网格N4–512×2初值共16，16达到残差阈值；完整实际形状向量和轨迹JSON/CSV。常数初值 N32误差0.00792463，N64误差0.00198163，N128误差0.000495438，约二阶；N512误差3.09655e−5，离散谱差1.40e−13，残差8.40e−10；斜坡起点所需迭代更多（例如N512 17 vs11）。cap演示显式未收敛，不评误差阶。离散谱误差与实际方程残差不是同一量。
公开需求与核实参照：
- UMD ALADDIN pin-ended Euler buckling 教学有限差分/eigenvalue 示例：https://terpconnect.umd.edu/~austin/aladdin.d/matrix-appl-buckling.html
- Purdue ME323 Lecture42 铰支边值问题与Euler临界谱：https://purdue.edu/freeform/me323/wp-content/uploads/sites/2/2019/12/Lecture42_annotated.pdf#page=5
- MIT 2.002 mechanics pinned/pinned Euler column 边界：https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/bc25a56b5a91ad29ca5c7419616686f7_lec2.pdf#page=12
node test.cjs；node build.cjs；node experiment.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
