# P65 平滑回声实验
打开 index.html 离线运行。用于传感器采样的教学仿真，不连接任何实体设备。

## 需求证据与参考
- [Arduino 官方模拟输入平滑示例](https://docs.arduino.cc/built-in-examples/analog/Smoothing/) 明确面向跳动/不稳定传感器读值；实际公开应用需求。
- [NIST 单滑动平均](https://www.itl.nist.gov/div898/handbook/pmc/section4/pmc421.htm) 等权最近样点平均。
- [NIST 指数平滑](https://itl.nist.gov/div898/handbook/pmc/section4/pmc43.htm) 指数衰减权重。这里作在线当前时点滤波，不采用其下一时点预测索引。

## 公平条件
SMA 因果 N 点滑窗，EMA y[n]=αx[n]+(1−α)y[n−1]，α=2/(N+1)。理论独立白噪声方差分别为 σ²/N 与 σ²α/(2−α)，匹配后相同；低频群延迟分别为 (N−1)/2 与 (1−α)/α 样点，同样相等。它们不是全频响应相同。采用确定性 LCG 与 Box-Muller 正态噪声，同一轨迹配对，每次 1200 样点/100Hz。前缀 SMA 用已有样点，EMA 从首值开始。噪声、正弦测量舍弃前500样点，阶跃RMSE舍弃前100；无噪声阶跃从2秒开始，50%和90%首次跨越以该点为0；相位通过正弦/余弦最小二乘拟合（-180～180°, 增益小于1e-8时相角不定义，显示为 —；存在相位缠绕，不表示实际时间延迟）。

## 实测结果
`node experiment.cjs` 运行16个种子(0–15)×3窗长(5/15/45)×3频率(.5/2/8Hz)，σ=.6，144配对。噪声和阶跃指标与频率无关，所以其独立条件数48，表中重复三次，不视为独立试验。噪声 SMA/EMA 各胜84/60（28/20独立条件），均值 .172199/.172161；阶跃 SMA/EMA 各胜21/123（7/41独立条件），均值 .197521/.191649；正弦 SMA/EMA 各胜28/116，均值 .520147/.470585。反例：seed0/N5/f=.5 时正弦RMSE SMA=.275709<EMA=.276152；seed0/N5/f=2 时 SMA=.319089>EMA=.318398。N=5的无噪阶跃90%延迟分别40和50ms。因此均值结果不是普遍优劣结论，也不可视为真实传感器性能；未模拟漂移、异常尖峰、混叠及时间不均匀。实际原始数据 evidence/paired.csv 与 experiment.txt。

## 迭代
V0 先写测试，失败日志 evidence/v0-red.txt，再实现模型，7/7测试（含零增益相角测试）。V1 UI 与阶跃/正弦曲线。V2 固定配对实验脚本和CSV。V3 输入改动立即失效、原始样点 CSV、真实 file:// Chromium 无网络验证（N=1、种子0、空值、390px）。
`node build.cjs` 构建；`node --test test.cjs`；`CHROME_BIN=/path/to/chromium python browser_test.py`。截图和日志均在 evidence。待独立复核。
