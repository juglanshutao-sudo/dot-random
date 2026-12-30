# 重心铺展实验
双击 index.html 离线，4–32点、种子0–4294967295、0–12次迭代可设。48×48 均匀栅格中心最近邻划分，点搬移至每区域所占离散栅格中心的均值。初始 LCG 做部分 Fisher-Yates 选取不同格点；若空区域，则保留旧点。最近距离差小于等于10⁻¹⁰时采用较小编号（按遍历更新规则，浮点近等价），绘制离散色块而非连续多边形。
## 固定实验
3种点数8、16、24，各8种子0、1、7、31、101、409、2048、4294967295；记录0–8次共216状态。归一MSE=Σ平方距离/48⁴，RMS=√MSE，CV=区域格数总体标准差/平均格数。每次交替重新分配与重心移动降低平方距离目标（浮点近等价容差）。独立 NumPy 向量化最近邻、重心回放与指标核验全部216状态。均值MSE 0.029029→0.013696；面积CV 0.496385→0.170006，末次相对初始24/24均降低；单步骤CV存在3次增加。因此CV非优化目标，不能推广为严格单调或全局最优、连续精确域结果。实际原始数据、CSV与验证日志均保留。
## 核实参考与实际需求
- [Du/Faber/Gunzburger, SIAM CVT Applications and Algorithms](https://epubs.siam.org/doi/10.1137/S0036144599352836) 真实压缩、数值积分、资源分配等需求和定义。
- [Du 等 Lloyd algorithm convergence](https://epubs.siam.org/doi/10.1137/040617364) 连续有界域原理与收敛研究，不代表本栅格实验已证明连续收敛。
- [MIT Information Theory, Scalar and vector quantization](https://people.lids.mit.edu/yp/homepage/data/itbook-2022.pdf#page=434) 量化误差与交替重心步骤的教学需求。
- [FSU Burkardt CVT Lloyd examples](https://people.sc.fsu.edu/~jburkardt/py_src/cvt_1d_lloyd/cvt_1d_lloyd.html) 可复现能量曲线示例及单位方形采样应用。
## V0–V3
V0 写确定性、能量/退化和输入测试，模型未存在的红灯；V1 真实栅格最近邻+重心；V2 216状态固定实测及 NumPy 独立向量化全样本复核；V3 双宽 Canvas、重复像素一致性、清除过期、错误值和 CSV 字节实测。
复验 node --test test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
