# 梁网格诊断台 · Beam Mesh Lab

**研究问题**：在相同等长网格和 Euler–Bernoulli 模型下，偏离节点的集中力通过 Hermite 形函数得到一致节点力矩与剪力，比直接加载到最近节点能否降低挠度误差？验证对象是已知解析解的细长简支梁，不是有限元商用系统替代品。

## 使用

直接双击 `index.html`，离线运行。移动力位置（a/L），更改网格和物理输入，比较两条计算挠度曲线、支反力与各网格误差；导出本次曲线 CSV。载荷对齐节点按钮给出反例边界：两法等价。无需安装或网络。

## 方法、假设和反驳条件

把梁长、EI 和集中力无量纲化为 1，使用两节点四自由度 Euler–Bernoulli 三次 Hermite 单元，求解静力刚度矩阵。端点仅限制横向位移。集中力以相同位置、大小分配至离散算子：一致方案 Fₑ=N(a)ᵀP，最近节点方案将力移到最近节点（允许移至支座）；后者可以改变支反力。比较基线为精确简支梁公式 w(x≤a)=P b x[L²−b²−x²]/(6 L EI)，另一侧对称式，其中 b=L−a。回到 SI 制时 w=P L³/(EI)·w̃。峰值误差由固定401点加精确载荷位置采样估计，不声称求到连续全局最大值。

预先检验：改变 a/L ∈ {0.19,0.37,0.63,0.81,0.5} 和 n ∈ {2,3,4,8,12,16,24,32}；任何偏离节点时一致方案不优于最近节点即反驳当前声明范围内的假设。对齐节点两法应该等价。误差以相同参考峰值归一化，不分别采用两种方法自己的归一基准。没有人为选择更优网格。

`node experiment.cjs`（Node v24）生成 [原始40案例 CSV](evidence/grid.csv) 和 [汇总](evidence/experiment.json)。33 个偏离节点样本全部一致方案更优；7 个对齐样本两法等价。a/L=0.37,n=4 时 0.4261% 对比 24.1008%；n=8 时 0.00114% 对比 0.7516%。n 从 8 到 12 并不保证单调下降，说明载荷与网格相位有影响。**结论仅在实验范围支持，不是一般性证明**。模型只描述线弹性细长梁、小挠度、恒定 EI、单点载荷；不可用于屈曲、剪切形变、接头、塑性与动态、安全签审。

## 三个实际参照（公开资料核验 2026-12-30）

1. [TU Delft Computational Modelling: Euler–Bernoulli beam elements](https://teachbooks.tudelft.nl/computational-modelling/structural_linear/euler_bernouilli.html)：核对 Hermite C¹ 单元、刚度矩阵和等效节点力/力矩的文档；本作将其用于可直接观察的点力位置敏感性。
2. [A. F. Bower, Applied Mechanics of Solids §8.7](https://solidmechanics.org/Text/Chapter8_7/Chapter8_7.php)：核查梁有限元的虚功与适用范围；本作明确不扩展到 Timoshenko/空间梁。
3. [MechaniCalc 梁计算器](https://mechanicalc.com/calculators/beam-analysis/) 与 [解析梁挠度表](https://mechanicalc.com/reference/beam-deflection-tables)：实际查阅产品与解析参考文档，学习以工程图、反力和挠度表达结果；本作专注离散误差学习，未支持一般约束和组合载荷。

## V0–V3 与证据

- V0：无量纲模型及节点对齐、反力平衡、解析中心载荷基准，6 个实际模型测试（[日志](evidence/unit-tests.txt)）。
- V1：完整离线应用，图、参数、网格表、反力和 CSV。无外部依赖。
- V2：作者真实浏览器检查，参数变化、对齐按钮、无效输入、下载；**非独立审查，正式独立评审待执行**。
- V3：定量比较固定网格系列与反例程序，记录非单调收敛；桌面和窄屏输出。
- 视觉候选：传统工程纸图（选，用颜色与图线区分方法）、深色求解终端（不利读图）、全屏拖动结构模型（压缩数值证据）、报表式左右栏（反应慢）。保留一致的格线、反力与量纲。
- [实测桌面截图](evidence/desktop.png) / [390px 窄屏](evidence/mobile.png) / [浏览器日志](evidence/browser-tests.txt)。浏览器 Chromium 158，经 Playwright，未用实体硬件。

源码原创 JS、HTML/CSS；不含第三方代码或数据副本。重新构建 `node build.cjs`，重跑 `node --test test.cjs`；实验 `node experiment.cjs`；浏览器 `CHROME_BIN=/path/to/chromium python browser_test.py`（需要 Playwright Python）。

## v0.1.1 独立初评问题修复

补充输入框声明的实际 min/max 与有限派生量验证；E=1e-320、L=1e-300 等异常拒绝计算。编辑参数或网格时清除旧图、旧表及下载；滑动载荷则即时重新计算。 作者回归增加对应边界和陈旧状态浏览器检查；独立复验待签。
