# 网格扫掠实验
直接打开 index.html，离线比较二维单位方域零 Dirichlet Poisson 制造解。残差为 −Δ_h u−f 的无穷范数，误差为格点与连续真解的无穷范数。不形成稠密矩阵。
## 真实实验
node experiment.cjs 生成 evidence/experiment.csv：N=8,16,32；初值零/棋盘/0.7真解；残差阈值1e−4/1e−7；两算法共36条，36条收敛，18个配对均为GS扫掠少。零初值阈值1e−7下 N8:242/122；N16:985/494；N32:3958/1980 (Jacobi/GS)。N8/16/32 GS真解误差约0.01295074/0.00321896/0.00080357。更新数=扫掠×内部节点数，不含检查、缓存、并行成本，不声称墙钟加速。暖启动使用已知真解，仅作教学对照。
## 公开需求与参照（已检索正文）
- BYU ACME Poisson 实验，要求实现五点差分边值问题：https://labs.acme.byu.edu/Volume4/PoissonEquation/PoissonEquation.html （教学实验需求）
- NCSU 数值分析4.4.4，Poisson 五点 Jacobi/GS：https://zhilin.math.ncsu.edu/TEACHING/MA580/ma580_book.pdf#page=71
- Cornell CS5220 迭代解法与二维 stencil、数据依赖：https://www.cs.cornell.edu/courses/cs5220/2024fa/slides/16-sparsela.html
## 验证
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。V0红/绿、V1图/数、V2真实数据、V3双宽交互截图。仅作者验证，待独评。无联网依赖。

v0.1.1：改变实验参数即清空上次图与表，提示待重算。真实双宽浏览器红→绿复验；数值模型、实验数据未改。
