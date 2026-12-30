# 仿射种子图谱
离线双击 index.html。三个原创系数预设，可编辑三个仿射映射各 2×2 矩阵、位移、权重，给定固定种子和1000–100000采样点数，使用 Canvas 等比例着色点云和 PNG 下载。每个矩阵最大奇异值不超过 .92（浮点边界容差1e-14），保证严格收缩；权重1–100、位移±1；丢弃前120步，显示实际频率和归一概率。用 LCG 原始32位状态，按权重抽样，图形可重复生成。有限点云不等于精确吸引子，不估算维数，也不宣称独立同分布 random 实验（确定性伪随机）。理论界为固定起点原点下 ||x|| ≤ B/(1−ρ)，每步仿射范数不超过 ρ||x||+B；实际渲染按样本边界等比例居中。原创新系数，不复制示例图形。
## 核实参考与实际需求
- [Loyola Marymount University IFS notes](https://cs.lmu.edu/~ray/notes/ifs/) 仿射映射及可编辑教学示例。
- [Boston University IFS applets](https://math.bu.edu/DYSYS/applets/fractals/IFSs/IFSs.html) 收缩映射定理及教学交互需求。
- [MathWorld IFS](https://mathworld.wolfram.com/IteratedFunctionSystem.html) chaos game、概率与吸引子的区别。
## V0–V3
V0 先写模型测试，无模块红灯；V1 实现矩阵范数和点生成，发现严格相等测试将正常浮点0.7000000000000001判错，保留初始失败证据并使用1e-12数值容差；V2 30,000实际点的映射回放、界检查、概率计数及非法输入；V3 两宽真实浏览器三预设像素确定性、参数改变清除旧图、非法范数拒绝及PNG签名。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
