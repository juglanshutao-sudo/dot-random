# 矩形波双重构实验 P465
直接打开 index.html。周期矩形函数 Fourier 部分和的 Gibbs 超调以及 Cesàro/Fejér 平滑是实际信号处理与数学教学需求。
- NIST [DLMF §6.16](https://dlmf.nist.gov/6.16) 跳跃处 Gibbs 非一致收敛。
- NIST [DLMF §1.15](https://dlmf.nist.gov/1.15) Cesàro 均值和 Fejér 核。
- MIT [Fourier Analysis](https://ocw.mit.edu/courses/res-18-015-topics-in-fourier-analysis-spring-2024/mitres_18_015_s24_full_lec.pdf#page=12) 非负单位积分 Fejér 核。
- MIT [Differential equations square wave lesson](https://live.ocw.mit.edu/courses/es-1803-differential-equations-spring-2024/mites_1803_s24_topic22.pdf#page=6) 课程实际展示有限重构超调。
输入占空比0.1–0.9，最高谐波数1–128。周期1，关于0偶函数，|x|<d/2为1，>为0，跳点0.5（浮点1e−12邻域识别）；离跳点<=0.05周期为近区，否则远区。S_N 使用普通部分和；Fejér 是 S0,...,SN 的算术平均，同一最高谐波。近/远区 2048 中点 MAE、超调和极值是有限网格数据，不是连续最大值。固定实验30组；原始 JSON 包含摘要和确定性探针；Python oracle 从复指数解析积分构造独立系数并计算全部网格误差；不把 Fejér 无超调解读成处处更准。图上纵轴固定 −0.25…1.25，测试绘制范围；高频显示曲线最多1025点并明确标注。
复现 node build.cjs；node test.cjs；node experiment.cjs；python oracle.py；CHROME_BIN=/path/to/chromium python browser_test.py。
