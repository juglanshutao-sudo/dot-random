# 噪声接缝实验室 P103
双击 index.html。固定5×5独立伪随机值网格（值噪声，非梯度Perlin噪声），张量积双线性框架只替换每轴权重 w。线性、smoothstep三次、smootherstep五次，展示相同数据的三种纹理与接缝单侧导数。
## 精确实验
12种子31–42，每种子2轴×3内缝×4段×3位置=72缝点，共864×3插值=2592行。固定h=.001，单侧一阶3点、二阶4点；解析导数用插值权重的端点导数乘相邻值差，法向跳量绝对值。梯度方向的连续性受相邻格共有边界保障；此实验只测法向且避开格点角，理论端点公式给出一般连续性的数学依据。线性一阶不必连续、分段二阶零但不能称C2；三次端点w'=0使C1，w''非零故不必C2；五次w'/w''端点皆零。有限差分截断/浮点误差不代表解析不连续。非周期，单位网格，只比较一个尺度，不评价审美、计算性能、真实连续空间随机过程。
## 核实参照
- [Ken Perlin Improving Noise (2002)](https://www.cs.rpi.edu/~cutler/classes/advancedgraphics/S23/papers/perlin_improving_noise_2002.pdf)：真实研究中二阶接缝连续性需求；此处为更简单值噪声，不复制或宣称实现该论文梯度噪声。
- [NDLI Improved Noise bibliographic record](https://ndl.iitkgp.ac.in/re_document/acm_dl/12345678_acm/15267)：研究动机和索引。
- [Perlin author's reference implementation](https://mrl.cs.nyu.edu/~perlin/noise/)：五次fade权重；仅参照权重数学，独立编写值格实验。
## 实际迭代
V0 核心解析/差分与端点单测；V1 同网格三纹理；V2 原始固定实验 JSON、CSV、解析/数值剖面；V3 Chromium 逐项下载CSV对照、空及零种子、窄宽双截图。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。

V0.1.1 独审指出严格端点单测对二阶五次端点 -0 与 +0 区别；端点结果归一为正零，数值含义不变，保留失败日志并重跑Node和Chromium全量CSV。
