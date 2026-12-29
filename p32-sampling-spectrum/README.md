# 频谱折叠台 / Sampling Spectrum · P32
**实际需求：** 信号采样基础学习者观察 Nyquist 折叠、DFT 频率分辨率、加窗泄漏；非音乐、非真实采集设备，所有数值来自生成的基础余弦。通过实际曲线与导出验证公式。

## 使用
双击 index.html，设置采样率4–2000 Hz、点数16–512、两路余弦频率0–10000 Hz、幅值±100、相位±3600°。点击计算；时域显示连续合成真值与离散样本，频域同时比较矩形窗和周期 Hann。混叠例=Fs100、90Hz余弦；泄漏例=Fs100、10.4Hz、100点；第二分量默认幅值0。频率折叠表、最高 bin、bin频率间隔和可下载样本/频谱 CSV。任何参数编辑使旧导出失效。
原信号图只显示前14个采样间隔；极快源频率导致连续绘图存在视觉混叠时，明确省略绘制原线而保留正确计算的样本点。实际数据均是合成，不假装采集或播放音乐。

## 算法与数值边界
均匀采样 t_i=i/Fs；每分量为 A*cos(2π f t+φ)。折叠有符号频率将 f modulo Fs 折至 (−Fs/2,Fs/2]，绝对值为单边频率；正负折叠可能改变相位（余弦无相位时±相同）。Fs/2为边界，不应把单频峰值当做相位可恢复的证据。
直接 DFT X[k]=Σ x[n]w[n] exp(−2πikn/N)，不伪称 FFT；矩形w=1，周期 Hann w=0.5−0.5cos(2πn/N)。显示单边幅值 |X|/Σw ×2（DC、偶数N的Nyquist只乘1）；奇数N最后一个正频率普通乘2。幅度归一只补偿相干增益，泄漏、重叠和相消仍存在。能量用 raw_power=|X|²/N² 的单边折算，与加窗后时间平均平方核对；不是PSD。
真实自测：Fs100/N100/10Hz/A2时两窗峰值2（浮点误差约1e−15）；90Hz与10Hz余弦所有100样本在1e−11内相等；50Hz Nyquist A3峰3，DC A2峰2；双分量奇数N Parseval 差4.44×10⁻¹⁶。在固定10.4Hz示例，频谱 bin 7..14之外 raw_power 矩形0.0220649290/Hann 0.0000044290；窗口本身也降低总能量，因此这不是归一化旁瓣衰减的广泛结论。
 
## 真实参照（2026-12-30 查阅官方文档）
1. [NumPy DFT](https://numpy.org/doc/2.1/reference/routines.fft.html) — DFT定义、实信号频域排列与归一。此处直接求和并展示单边幅值。
2. [MathWorks Data Acquisition Toolbox User Guide](https://www.mathworks.com/help/pdf_doc/daq/daq_ug.pdf#page=40) — 混叠和采样不足的工程风险；本作无实际采集/抗混叠滤波器。
3. [SciPy Signal Processing tutorial](https://docs.scipy.org/doc/scipy/tutorial/signal.html) 及 [periodic Hann](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.windows.hann.html) — 加窗主瓣/旁瓣权衡，周期 Hann 用于频谱分析。没有复制其源码。

## V0–V3
V0 DFT数值、混叠同列、Parseval、奇偶端点幅值和错误输入实际断言。V1 参数、时间/频率曲线、两窗、折叠真值/CSV。V2 作者自检高频绘图区省略危险视觉伪像，未计算新配置时阻止旧导出，非独立审核待办。V3 泄漏例、实际导出读回与手机浏览器回归。
设计对照：实验示波器暗底、白背景网格、频谱仪黑屏、纸质信号处理手册（选白底清晰双色线及采样点）。不借用音频或在线依赖。
`node build.cjs`、`node test.cjs`、`CHROME_BIN=/path/to/chromium python browser_test.py`。证据 [模型](evidence/model-test.json) [浏览器](evidence/browser-test.txt) [桌面](evidence/desktop.png) [小屏](evidence/mobile.png)。正式独立验收、保存由根负责。


## 最终独立验收
本交付快照对应版本 `0.1.0`，入口 SHA-256 `78125ec5c9c8b93ee6914c19b842defd357de00d25ccf132b249e1b2948c5ab2`，由 1 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/root/P32.md)
