# 速度重建实验台 · Velocity Window

## 研究问题和真实任务

位置采样附加噪声后，直接差分放大噪声；局部低阶多项式的拟合导数是否总比三点差分更准确？将慢信号、快信号和噪声强度分开比较，保留反例和边界误差。直接打开 `index.html`，生成实验样本或导入 `time_s,position_mm` CSV，调节窗口和阶数、看速度曲线、噪声增益并导出。外部数据没有速度真值，不显示虚假的 RMSE。

## 方法、控制变量、反驳指标

基线：用三点局部二次插值取导，包括内部中央及边界单侧三点差分；支持非均匀时间步。实验方法：滑动全窗口、向端点平移窗口，局部时间相对中心点并按窗口最大绝对时间尺度归一化；拟合阶数 2 或 3。解小正规方程得到导数线性权重，病态时间戳拒绝。结果为 mm/s，位置噪声增益=权重的二范数（1/s），只在独立等方差加性噪声下有理论标准差意义。拟合是非因果离线估计，未测在线延迟。

可复现合成轨迹 x(t)=2 sin(2πft)+0.4 sin(1.7·2πft) mm；真值速度为解析导数。dt=0.01s，共 201 点。LCG 随机种子通过 Box–Muller 生成独立近似正态噪声样本；f∈{1,3,8} Hz，σ∈{0,0.05,0.15} mm，拟合窗口∈{5,11,31} 点，二次拟合，种子 1–10；逐案例比较速度全区 RMSE，另留存内区、端区 RMSE。若窗口过大导致偏差，拟合法可能劣于基线；不通过排除反例证明普遍优越。

`node experiment.cjs` 完成 **270 个**控制案例。实际结果：[原始 CSV](evidence/grid.csv) / [组间平均](evidence/aggregate.csv) / [汇总](evidence/experiment.json)。拟合更准 91、差 179，**普遍更准的假设被反驳**。f=1Hz、σ=.15mm、11 点窗口，平均 RMSE 由 11.316 降到 1.729 mm/s（10/10 种子）；f=8Hz、无噪、31 点窗口却从 4.327 升到 76.155 mm/s，表明高速信号的大窗口严重失真。种子在无噪工况重复，不能解释为270个独立实验。结论仅对选定轨迹、频率、噪声和离散参数成立。未做实际测量设备、其他噪声谱、在线滤波或真实地面真值外检验。

## 三个真实参照（2026-12-30）

1. [SciPy Savitzky–Golay coefficients](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.savgol_coeffs.html) 及 [端点拟合文档](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.savgol_filter.html)：核验导数、系数、有效采样间隔和边缘窗口的意义；本作局部拟合支持不等时间间隔但正规方程数值条件有限，非 SciPy 全功能移植。
2. [NumPy gradient](https://numpy.org/doc/stable/reference/generated/numpy.gradient.html)：三点差分的二阶内部、边界及不均匀采样公式作为可解释基线。
3. [Savitzky & Golay 1964 论文](https://doi.org/10.1021/ac60214a047) 与可读 [NASA ADS 文献摘要](https://scixplorer.org/abs/1964AnaCh..36.1627S/abstract?ads_compat=1&fromADS=true)：原始问题为实验物理数据的微分和滤波；仅查文献元数据及摘要，未完整阅读付费正文。本作不主张新算法，而提供已有方法在特定测量任务下的可证伪参数对照。

真实需求来自原始论文实验数据微分与现代数值库明确支持的工作流程，非声称进行了实际用户访谈。

## V0–V3 与证据

- V0：二次多项式（含不规则时间点）的准确导数、已知三点/五点系数、复现种子、错误输入和快信号反例，5 个真实单元测试通过（[日志](evidence/unit-tests.txt)）。
- V1：可操作导入和导出；两估计曲线、位置采样、真实与无真值状态区分。
- V2：作者浏览器操作、无效输入、反例、导入、CSV 下载和小屏验证，**非独立评审**。
- V3：频率×噪声×窗口×种子成组实验，明确 RMSE 区分与端点噪声增益，使负结果可复现。风格比较：仪器字图（选）、实验室波形示波器暗底、教学公式板、结果单页；图+误差+控制区同时呈现。
- [真实桌面](evidence/desktop.png) / [390px 手机](evidence/mobile.png) / [浏览器日志](evidence/browser-tests.txt)。

源码原创、无外部依赖，`node build.cjs` 重建、`node --test test.cjs`、`node experiment.cjs`；`CHROME_BIN=/path/to/chromium python browser_test.py`（Python Playwright）。

## v0.1.1 独立初评问题修复

导数权重、噪声增益、估计值与图形范围均验证可表示性；极小时间差1e-320、±1e308位移输入安全拒绝。编辑信号/CSV使数据失效；编辑窗口/阶数保留样本但清旧估计并禁用导出，需重新估计。 作者回归增加对应边界和陈旧状态浏览器检查；独立复验待签。
