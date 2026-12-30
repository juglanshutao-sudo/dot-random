# P81 热纹时间步实验 v0.1.0
双击 index.html 离线探索一维热扩散显式差分稳定性。单独于稳态热阻网络，无量纲偏微分方程教学。
## 核实来源与需求
- [UC Berkeley Math228B: Finite Difference Methods for PDEs](https://persson.berkeley.edu/math228b/html/finite_difference_methods_for_PDEs.html)：FTCS 数值课例和线性稳定性。
- [Harvey Mudd College Physics 64: Partial Differential Equations](https://saeta.physics.hmc.edu/p064/PD-PD5.html)：实际公开热方程FTCS示例、差分与模态稳定性，教学需求。
- [University of Toronto: Separation of variables for heat equation](https://www.math.toronto.edu/ivrii/PDE-textbook/Chapter6/S6.1.html)：Dirichlet端点下正弦特征解。
## 模型
u_t=u_xx，x∈[0,1]，两端固定0。初值 sinπx+εsin((N−1)πx)，解析各模态乘 exp(−(kπ)²t)。FTCS当前层左右差分与显式更新，Δt=r/N²，最后不足整步缩短到共同终点。有限网格放大因子 g_k=1−4r sin²(kπ/(2N))，全谱稳定条件 r≤1/[2cos²(π/2N)]；r≤.5跨网格充分。ε可设0，但浮点舍入仍可激发高模态。RMSE只在内部节点，Math.hypot避免平方溢出，实际最大允许条件N64,r=.8,T=.1,ε=.01仍有限。仅数值教学，不用于现实热工安全设计。
## 实测固定实验
node experiment.cjs 共20轨迹，N∈{8,16,32,64}，r∈{.25,.49,.5,.51,.65}，ε=1e−6，T=.1。完整原始统计见 evidence/experiment.csv。r=.25 时N8/16/32/64终点RMSE依次约1.749e−3、4.293e−4、1.060e−4、2.631e−5，网格加倍误差约1/4。r=.51 时N8稳定（上界.51978），N64不稳定（上界.50030），终点RMSE约9.46e6。r=.65,N8 虽全谱不稳定，短时终点误差仅.01059；因此短时小误差不证明稳定. N64同r终点RMSE约9.1e121。仅这一特定初值/网格/时间，未涉及复杂边界与真实材料。热图颜色饱和|u|>=1，不掩盖数据大的事实（读数和CSV保留幅值）。固定每次计算参数，随N改变高频扰动的模态索引；不应把跨网格扰动实验视为严格同一初始函数的高频收敛；低频主导，ε可设0做纯模态收敛。
## 实际V0–V3
V0 先测试FTCS和解析对照，后模型；V1 参数、剖面和时空热图、时间定位；V2固定20实验和原始CSV；V3真实 file:// 浏览器稳定/不稳定、时间、CSV、非法和390px测试。此外评审预查发现平方溢出，新增先红后绿测试 evidence/rms-red.txt 改用稳定范数，7/7通过。
重建 node build.cjs；node --test test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。待独立复核。
