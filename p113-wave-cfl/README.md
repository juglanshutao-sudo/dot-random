# P113 弦波格点实验
直接打开 index.html 离线探索无损一维弦波，不同于扩散方程。
## 真实参照与需求
- [Arizona State PHY494: PDE Wave Equation](https://asu-compmethodsphysics-phy494.github.io/ASU-PHY494-2019/2019/04/25/18_PDEs_waves/)：中心显式时间步和von Neumann稳定性教学。
- [BYU ACME Wave Equation lab](https://labs.acme.byu.edu/Volume4/WaveEquation/WaveEquation.html)：实际公开任务要求对比数值u与解析站波sin(2πx)cos(2πt)，直接需求。
- [MIT CBA Problem Set Numeric PDEs](https://fab.cba.mit.edu/classes/864.20/people/erik/psets/05.html)：显式差分波动方程、放大因子和稳定性公开习题。
## 模型
归一x∈[0,1]，波速1；u_tt=u_xx，两端固定0，初值sin(kπx)+εsin((N−1)πx)，初速度0。每模态解析乘cos(mπt)。中心空间与时间差分 uⁿ⁺¹=2uⁿ−uⁿ⁻¹+C²(uⁿⱼ₋₁−2uⁿⱼ+uⁿⱼ₊₁)，初始第二层u¹=u⁰+C²Δ²u⁰/2。为共同终点T采用全程相同Δt=T/ceil(TN/C请求)，实际 CFL=Δt N（计数容许1e−12浮点舍入）。离散色散 ω_num=2 asin(C sin(mπ/2N))/Δt，若参数>1该模态无实频率、失稳；有限网格C<1/cos(π/2N)全模态振荡，等号临界重根不能视为一般稳健稳定；C≤1为常用网格无关充分条件。C=1时在此零初速度和正弦初值的网格点精确至舍入。RMSE用Math.hypot避免平方溢出，计算超界明确报错；允许最强失稳N64,C1.2,T4,ε.01实测数值有限。范围N8–64，k1…N−2，C请求.3–1.2，T .02–4，ε0–.01。
## 实验数据
node experiment.cjs固定12组，N16/32/64×请求C .5/.9/1/1.1，T4，k2，ε1e−8，原始表 evidence/experiment.csv。实际C随N与终点调整（表有实际值）。C=.5时最大RMSE约.08296,.02042,.005064随网格加倍约四分之一；相速度比 .99517,.99879,.99970。C=1时三组最大误差均约2e−15。请求1.1时，N16实际C1.08475，终点RMSE7.36e11；N64实际C1.09871，终点RMSE4.02e80。注意主低模态仍有实频率（比值略高于1），但高频微扰放大导致整体失稳，不能把某个模态存在实频率或短时误差小当全谱稳定。高模态索引随N变化，跨网格非严格同一微扰函数；纯低模态测试 ε=0 另验证网格收敛。仅这个理想问题，非真实弦、安全或声学工程设计。
## V0–V3
V0六条测试先失败再实现CTCS及解析参照。V1 剖面、时刻和相速图。V2 固定12组统计、完整轨迹导出。V3 浏览器实际验证稳定/失稳、C=1、游标、CSV、无效和390px。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。证据日志、真实双宽截图及原始表在 evidence。待独立复核。
