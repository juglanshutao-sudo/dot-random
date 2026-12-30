# 特征路径实验
A=Q diag(1,1−gap,.1)Qᵀ；Q=I 或 Householder I−2vvᵀ/(vᵀv)，v=(1,2,3)。初始向量为 Qc 后归一化。幂法真正矩阵向量乘，RQI真正部分主元消元解位移系统。残差≤阈值为近似本征对；主元≤8ε max(1,max|A−ρI|)停止（可能ρ已经很准但残差仍较大），无虚构扰动或伪收敛。精确对角零主分量不能得到主本征向量，旋转浮点会泄漏。步数不等于耗时。
真实固定实验：4 gap×2 Q×4 初值×2法=64条，47收敛、4达到3000步上限、13近奇异中止，完整每步 x/ρ/分量/残差无损 gzip JSON 及CSV。gap=.001 对角 [1,1,1] 幂法3000步残差约4.96e−5，RQI 6步残差9.82e−11却得到中间本征值.999，不同目标。gap=.001 对角[0,1,.1] 幂法9步到.999，RQI残差8.99e−10近奇异停止，不作优劣强判。oracle.py 用已知谱坐标独立重算每个状态ρ和残差（作者交叉验证并非独立评审）。
公开需求与核实来源：
- Utah Math6610 Qualifying Exam Q4 比较两法收敛：https://quals.math.utah.edu/questions/2571/
- MIT 18.335 Numerical Methods, Rayleigh quotient and power iteration：https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/f1ce20d2c382d61127d8948b42dd0c86_MIT18_335JS19_lec16_reading.pdf#page=1
- UT Austin FLAME RQI exercise与每步求解：https://www.cs.utexas.edu/~flame/tmp/chapter12-the-rayleigh-quotient-iteration.html
node test.cjs；node build.cjs；node experiment.cjs；python oracle.py；CHROME_BIN=实际Chromium路径 python browser_test.py。V0–V3见PLAN。作者验证。

原始数据保存为 evidence/experiment.json.gz，使用 gzip -dc evidence/experiment.json.gz > experiment.json 解压；未压缩原字节 SHA-256 见 evidence/experiment-json.sha256。脚本直接写入 gzip，oracle.py直接读取；所有原始数据保留。
