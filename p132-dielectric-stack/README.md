# P132 介质阶梯场
双击 index.html 完全离线，线性理想介质层状平板电容教学。
## 三个核实参照与需求
- [University of Rhode Island PHY204 Stacked Dielectrics](https://phys.uri.edu/gerhard/PHY204/PHY204-lecture14.pdf#page=7)：层状介质沿厚度串联、与侧向并联区分。
- [University of Tennessee ECE341 Homework 9](https://web.eecs.utk.edu/~ggu1/files/ECE341_HW9Ans_Spring22.pdf#page=11)：真实课堂习题要求不同介质串联的层间电压与D连续，需求证据。
- [University of Mississippi Phys212 Review: Capacitance](https://www.phy.olemiss.edu/~luca/phys212/Review/26_Capacitance.html)：平板电容、串联、电场能量密度与介电常数。
## 模型
两平板面积A相同，层厚d₁,d₂沿法向堆叠，忽略边缘、界面没有自由电荷，理想各向同性线性介质、各层均匀。顶板自由电荷Q，底板−Q，D=Q/A法向连续，Eᵢ=D/(ε₀ εrᵢ)，Vᵢ=Eᵢdᵢ（有符号沿顶→底电势降）。底板电位0，顶板V=ΣVᵢ。C=ε₀ A/Σ(dᵢ/εrᵢ)，等价两个Cᵢ=εᵢ A/dᵢ串联。固定电压输入时Q=CV，固定电荷输入时V=Q/C。能量密度uᵢ=½εᵢEᵢ²，能量Uᵢ=uᵢ A dᵢ，ΣUᵢ=½QV；负号使电场反向，但储能不为负。图中电位在各层线性变化，E阶梯变化，D恒定。介质本体极化束缚电荷未画，界面法向D连续不等于E连续。
输入面积1–1000cm²，厚度各.1–20mm，εr各1–100，固定V ±100V或固定Q ±100nC；无效输入拒绝。默认面积100cm²、d1=1mm/εr1=2、d2=2mm/εr2=4、V=12V，两层电压各6V，E1=6000V/m、E2=3000V/m、C约88.5419pF、U约6.375nJ。固定Q与固定V往返及能量分解测试。纯理想电静力教学，固定Q时输出电压可非常大，但不能作为真实耐压/材料击穿/绝缘、电容器规格、储能设备设计或安全结论。未考虑漏电、损耗、极化非线性与实际边缘场。
## V0–V3实做
V0六项测试先红后实现公式，V1比例层图和电势折线，V2两种边界、同/异介质和分层电荷/能量校核，V3实际离线Chromium固定Q/V切换、负场正能、无效与390px。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含验证日志及双宽截图，待独立复核。
