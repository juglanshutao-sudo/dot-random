# 层流压降谱
理想水平圆直刚管、不可压牛顿流体、无滑移且稳态充分发展层流。Poiseuille双向互算 Q=πD⁴Δp/(128μL)，平均与中心速度、绝对Re、Darcy f=64/Re，Re=0不定义。Re<2300及入口0.05ReD为粗略筛查，不保证真实状态。超界仍显示假设数学量而非真实预测；不做现实设备或安全设计。
公开需求及核实参照：
- University of Virginia PHYS241L，Poiseuille实验测粘度和压差流量：https://galileo.phys.virginia.edu/classes/241L/poise/poise.htm
- Embry-Riddle Internal Flows，四次方关系、充分发展假设、管径问题：https://eaglepubs.erau.edu/introductiontoaerospaceflightvehicles/chapter/internal-flows/
- Georgia Tech hosted Lautrup exact laminar flow，Re转换及抛物线流量：https://cns.gatech.edu/~predrag/courses/PHYS-4421-04/lautrup/book/exact.pdf#page=9
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
