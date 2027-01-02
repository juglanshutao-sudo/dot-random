# P881 层间余响：理想声学双层周期的带隙

直接打开 `index.html`。无服务器、无 CDN、无素材授权依赖；全部示意图由本项目 SVG 生成。适于物理教材中的线性、无损声学与周期传播现象。比较阻抗比、相位不对称、层对数和频率对无限周期判据及有限堆叠透射的影响。P403 的单界面反射不同；此处讨论**周期矩阵特征值与有限叠层**。

## 公共资料与需求依据
- Shen / Cao, *Acoustic bandgap formation in a periodic structure with multilayer unit cells*, Penn State research publication, 2000：[研究记录](https://pure.psu.edu/en/publications/acoustic-bandgap-formation-in-a-periodic-structure-with-multilaye/)。使用传递矩阵与 Floquet 定理求周期多层色散，对应本项目半迹判据。
- COMSOL *Sonic Crystal* [官方实例](https://ws-bos.comsol.com/model/sonic-crystal-16925)。分别计算单元晶体能带和有限晶体的透射损耗，说明实际教学/建模需要比较两者。此项目是不同的 1D 理想流体模型，无二维散射体或粘性。
- Song / Mo / Bolton, *A general and stable approach to modeling and coupling multilayered acoustical systems with various types of layers*, JSV [原始研究 DOI](https://doi.org/10.1016/j.jsv.2023.117898)。研究两端反射、透射、吸收和多层矩阵的数值稳定性；本演示限制层数与阻抗比，不宣称可处理任意极端参数。
- COMSOL [声子带隙建模说明](https://www.comsol.com/blogs/modeling-phononic-band-gap-materials-and-structures/)，阐明周期干涉的带隙与有限范围理解。公开需要是据此所见的周期介质建模与教学需求，不是私人客户或实地测试。

## 模型
时间依赖 exp(+jωt)，状态向量为 [p, Z_A u]。一层从右到左 M(z,δ)=[[cosδ, jz sinδ],[j sinδ/z,cosδ]]；δ_A=π(f/f₀)(1+σ)/2，δ_B=π(f/f₀)(1−σ)/2。单元矩阵 M_A M_B，归一化的 z_A=1、z_B=Z_B/Z_A。无损矩阵 det=1，χ=(M₁₁+M₂₂)/2，Bloch 本征值乘积为1。|χ|≤1 为传播/边缘，|χ|>1 的 κa=acosh|χ|。数值分类有 1e−12 半迹容差。

令 M_cell^N = [[a,jb],[jc,d]]，两侧都是 A 的理想半无限介质，T=4/[(a+d)²+(b+c)²]，R=((a−d)²+(b−c)²)/[(a+d)²+(b+c)²]。T、R 为功率比，非振幅。图谱透射 T 以平方根伸展来显示低透射，已在图例标明。色带只是周期顺序。频率为无量纲，不是实际工作频率；无实际材料参数、声压级别、阻尼、横模、装置设计、测量或降噪选型能力。

## 实验/结果
test.cjs 是预先写好的模型检验（初次因模型不存在失败），扫频、阻抗、相位差、N、极限与能量守恒共 3412 项通过。
oracle.py 在每个界面上对前／后向波振幅建立全局线性方程，不直接使用总传递矩阵；135 案包括随机固定种子与解析极限，功率最大绝对差 1.54e−14，连续条件最大残差 1.42e−15。CSV 与 JSON 提供复现，四分之一波例 z=3，N 增加时 T 快速衰减；有限层并非绝对不透声，通带也可能出现反射。

运行：
```bash
node test.cjs
OPENBLAS_NUM_THREADS=1 python oracle.py
node build.cjs
node dom_smoke.cjs
CHROME_BIN=/path/to/chromium python browser_test.py
```
Python oracle 需 NumPy，真实浏览器测试需 Playwright 和可运行的 Chromium；HTML 入口本身不依赖它们。当前运行环境的浏览器进程启动权限受限，browser_test.py 已备但本作者没有实机截图或布局通过证据；mocked DOM 测试仅验证 JS 控件逻辑，不能代替视觉验收。
