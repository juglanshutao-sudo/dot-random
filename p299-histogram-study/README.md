# P299 柱宽选型实验室
固定已知支撑[0,1]对比Sturges与Freedman–Diaconis。两者基于相同样本、共同区间；不是默认样本极差版本。用线性插值分位数，bin数ceil(1+log2 n)与ceil(1/(2IQR/n^(1/3)))，夹至1–128，零IQR用Sturges。LCG种子0–2³²−1，uniform U(0,1)、对称triangle、0.5×U(0,.25)+0.5×U(.75,1) 混合；逆CDF。密度归一和共同纵轴，ISE exact piecewise Simpson on polynomial square。独立Python采用CDF积分及真实密度平方解析面积核验，不复用JS Simpson。仅合成物，不推断现实分布。 
## 需求和核实参照
- [NumPy histogram_bin_edges](https://numpy.org/doc/stable/reference/generated/numpy.histogram_bin_edges.html)：选择不同区间估计器的真实统计可视化需求、FD与Sturges。
- [SciPy uniform](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.uniform.html)：标准均匀密度。
- [SciPy triang](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.triang.html)：标准三角分布。
## V0–V3 / 实验
V0写失败测试，V1生成/分箱/积分，V2图与导出，V3独立公式全样本 oracle 和真浏览器。
24种子×3样本规模(32/128/512)×3分布=216配对。原始数据 evidence/experiment.json；重跑 node experiment.cjs; python oracle.py。实际统计：
uniform groups 72 FD better 54 St better 17 tie 1 mean ISE St/FD 0.07926072014702691 0.04971938663058811
triangle groups 72 FD better 26 St better 31 tie 15 mean ISE St/FD 0.09098346851490163 0.10112301008112722
mixture groups 72 FD better 28 St better 44 tie 0 mean ISE St/FD 0.24752701653374565 0.29921298556857645
以上为合成有限实验（绝非普遍排序）。每行胜负以ISE差>1e-12判断，均值不是每次都赢。复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
