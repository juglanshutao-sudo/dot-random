# 离散增长分岔实验
双击 index.html，离散 logistic map xₙ₊₁=r xₙ(1−xₙ)，r 2.5–4、x₀∈(0,1)、δ 1e−12–1e−3且x₀+δ<1。两初值轨迹均0–768步。实际有限 Lyapunov 均值采第256–767步导数绝对值的对数；任一步恰零则−∞（模型用null表示并记录零数）；尾部最后128步与滞后1–32比较，容差1e−8，最小通过者仅称候选；首次差≥0.01、尾部128步平均差，不预言未来或无限步。差异对数图显示零差时截到10⁻¹⁶，计算指标不截。
## 实验结果
固定9参数(2.8,3.2,3.5,3.55,3.56995,3.6,3.83,3.9,4)各4种初值(.123,.271,.42,.5)，δ=1e−7，共36对，每对2×769个轨迹样本。独立Python binary64递推逐项一致、math.fsum统计复核。实际尾部周期候选：2.8为1、3.2为2、3.5为4、3.55为8（各4初值）；3.83为3且3个初值在21/23/25步已分离，说明敏感初期和尾部周期不矛盾；3.6及3.9各4个初值有限Lyap为正、未检出短期周期，首次分离55/49/64/120及21/23/22/51步；4的.5特殊初值精确1→0，尾部候选1却有限Lyap=ln4，说明局部指数不能直接等同于该轨迹非周期。仅有限双精度且确定性轨迹，不保证混沌数学证明或高精度轨迹一致。原始JSON gzip无损压缩，SHA为原解压字节。
## 核实参考和实际需求
- [Queen Mary University of London, Logistic map/period doubling notes](https://maths.qmul.ac.uk/~sb/cf_chapter3.pdf#page=1) 明确离散映射和倍周期，非连续ODE。
- [Cornell Computational Methods Period Doubling exercise](https://cac.cornell.edu/myers/teaching/ComputationalMethods/ComputerExercises/PeriodDoubling/PeriodDoubling.html) 真实数值非线性课程实验需求。
- [Robert May, Simple mathematical models with very complicated dynamics](https://www.nature.com/articles/261459a0) 1976基础研究（另见上两来源完整引文）。
## V0–V3
V0 已知固定/2周期/3周期与特殊r4初值测试先写无模型红灯；V1 真实离散递推；V2 36对轨迹原始压缩/哈希、独立Python逐点与有限统计；V3 双宽实际预设、特殊初值、错输入清空、SVG边界和CSV字节核对。
复验 node --test test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
