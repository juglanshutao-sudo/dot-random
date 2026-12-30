# P146 简支梁剖面图
双击 index.html 离线。简支梁多集中载荷和均布载荷的静力剪力弯矩教学。与网格/梁挠度分析不同，本项目用解析分段截面法。
## 三个核实参照与需求
- [Engineering Statics: Shear and Bending Moment Diagrams](https://engineeringstatics.org/VM_diagrams.html)：内力图定义和梁分类。
- [Engineering Statics: Section Cut Method](https://engineeringstatics.org/section_cut_method.html)：明确公开例题有多个集中力与均布载荷，要求求剪力及弯矩，实际教学需求。
- [Engineering Statics: Relations between Loading, Shear and Moment](https://engineeringstatics.org/VM_relations.html)：dV/dx=−w, dM/dx=V。
## 模型
L为水平跨度，左铰支A、右滚支B，只考虑竖向载荷，正P/w向下、负向上；支座反力正向上。集中力P作用于x=a，均布w从a到b（b>a），可重叠。总向下合力ΣP+Σw(b−a)，关于左端向下力矩 ΣPa + Σw(b−a)(a+b)/2。RB=力矩/L，RA=合力−RB。截面V左侧取左支座和截至截面各载荷的代数和，左右侧极限按是否计入恰在点上的载荷/支座反力区分。弯矩 M=RA x−ΣP max(x−a,0)−Σwℓ·(x−a−ℓ/2)，ℓ=max(0,min(x,b)−a)。正弯矩下缘受拉。均布载荷段内V线性、M二次；极值来自边界或V=0的解析位置，图仅每段离散绘制。载荷箭头长度不代表数值大小（带数值标签）；零力不绘制。图中截面可拖动，精确输入可选择恰在集中力点。若力重叠，标签可能重叠，以编辑区数值为准。
默认L10，w5N/m在1–4m，P10N在7m，RA14.25N,RB10.75N；中央集中12N/L6，左右剪力6和−6，Mmax18Nm；全跨均布4N/m/L8，RA=RB=16N，Mmax32Nm。
L.1–30m，最多12载荷（0载荷也可），位置0…L，点力±1000N，均布±1000N/m。真实铰滚支座可能不提供负反力拉力，模型允许有符号静力平衡，仅作为数学边界条件。无材料、梁挠度、截面应力、局部失稳、实际支座接触/承载或工程安全评价。
## V0–V3实际
V0先6项测试再实现解析器，V1支座及力图、剪力左右极限和弯矩，V2截面游标/精确输入、极值与平衡残差，V3真实Chromium集中/均布/混合、点力跳跃/端点、增删与空值、390px。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含原始日志与截图，待独立复核。
