# P129 格点平移实验
双击 index.html 离线。不同于热扩散/振动波方程，此项目求解周期线性平流有限体积通量。
## 真实核实参照和需求
- [LeVeque, Conservative Algorithms for Advection](https://faculty.washington.edu/rjl/pubs/hiresadv/0733033.pdf#page=3)：守恒有限体积形式和迎风、Lax–Wendroff通量。
- [Iowa State: Finite Volume Methods for 1D Scalar Equations](https://faculty.sites.iastate.edu/rossmani/files/inline-files/lecture1.pdf#page=44)：稳定性以及光滑/方波的超调和抹平对照。
- [Clawpack periodic advection gallery](https://www.clawpack.org/gallery/_static/apps/notebooks/classic/advection_1d/advection_1d.html)：公开学习实验明确要求更改迎风/LW和格点、终点比较周期平移，构成需求证据。
## 模型
u_t+u_x=0，速度1、周期 [0,1)，均匀N单元，未知量为单元平均。通量 Fup=q_j，FLW=(q_j+q_{j+1})/2−C(q_{j+1}−q_j)/2；更新 q_j←q_j−C(F_{j+1/2}−F_{j−1/2})，周期通量差望远镜求和质量守恒（有限浮点误差）。初形中心 .3，方波宽 .3，周期Gauss标准差 .06，各整数平移副本求和（保留中心±2周期，忽略的指数尾远小于浮点精度）；参照方波单元交叠精确、高斯8点Gauss–Legendre求积（非符号精确）。每个时刻初形右移 t（周期返回）。时间等分 T，采用实际CFL=T N/ceil(T N/C请求)，计数容许1e−12浮点舍入。C≤1理论稳定，C=1单元每步精确移位至浮点误差，C>1可能剧烈失稳。L1为单元绝对误差平均，离散质量=单元平均的均值，超调=max(0,max−1)，欠调=max(0,−min)；对近似周期高斯真实最大值约1，极细指数尾可忽略；这不是针对当前离散采样峰值的超调定义。N16–128、请求CFL .2–1.1，T .02–2。非数值失稳超过有限数值明确停止。
## 原始实验
node experiment.cjs 固定24组参数（2初形×3网格 N32/64/128×4请求C .5/.9/1/1.1），每组两法，共48轨迹统计，T=1，原始表 evidence/experiment.csv。N64/C=.5高斯终点L1迎风 .081704、LW .029495；但LW欠调 .05711，迎风无。方波相同条件迎风 .132026、LW .090748，LW超调.20966/欠调.20396；迎风无超调但峰被削平。C=1二法近浮点精确。N128方波请求1.1实际C1.0940，迎风L1约1.809e6、LW2.315e14，失稳强振幅的浮点抵消造成质量漂移（LW约.00568），因此不把数值质量当实际物理量。稳定实验误差和超调，不代表通用方法优劣或等成本/Godunov高分辨率；未加限制器、未变速、未非均匀网格、非真实流动安全分析。
## V0–V3实际执行
V0先写7条测试，再通量差分和单元平均。V1时间定位和三种剖面折线阶梯。V2固定实验、质量/L1/超调和完整轨迹CSV。V3真实离线Chromium CFL1/失稳/两初值/时间/CSV/非法/390px，保存双宽截图。
node build.cjs；node --test test.cjs（7/7）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence有原始数据和验证日志，待独立复核。
