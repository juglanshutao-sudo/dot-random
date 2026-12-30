# P131 桥路双半周
直接打开 index.html，完全离线，教学理想四二极管桥式整流，不涉及实际市电。
## 三个核实参照与需求
- [University of Florida ECE3111 Diodes Lab](https://mil.ufl.edu/3111/labs/lab7_u11_diodes.pdf#page=4)：真实公开课程要求比较桥式整流的两半周导通与理想输出波形。
- [University of Louisville ECE252 Lesson17](https://engineering.louisville.edu/raise/ECE252/L17.htm)：理想二极管模型和全波桥式整流路径。
- [UC Santa Barbara Bridge Rectifier demo](https://www.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/64.59.html)：全波桥式整流的输入峰与整流输出、滤波与未滤波区别。
## 模型
数学定义的理想浮置正弦输入 v_AB=Vp sin(2πft)，A与B是交流端，P、N为负载直流端。四理想二极管方向 D1:A→P、D2:B→P、D3:N→A、D4:N→B；符号横杠为阴极。v_AB>0时 D1/D4，负载路径 A→D1→P→R→N→D4→B；v_AB<0时 D2/D3，路径 B→D2→P→R→N→D3→A。过零或Vp=0时电流为零，不判定导通对。Vo=|Vin|，IR=Vo/R始终由P到N。无平滑电容，平均Vo=2Vp/π，RMS=Vp/√2，平均负载功率 Vp²/(2R)，非零输入输出重复频率2f。1000小段梯形积分均值与闭式对照。
默认 Vp12V,f50Hz,R100Ω，峰负载电流.12A，平均输出7.63944V，RMS8.48528V，平均功率.72W。参数Vp0–30V，f1–1000Hz，R1–10000Ω，只为模拟范围而非实际允许值，也不计算任何市电、真实电器、安全接线、二极管额定量、温升、非理想压降、反向恢复或滤波动态。
## V0–V3实际迭代
V0六条测试先失败后实现理想波形、导通对、零、均/RMS/功率。V1四二极管拓扑和导通高亮；V2输出/输入同尺度波形、负载电流和均值积分；V3真实离线Chrome正/负峰、过零、零输入、无效与390px截图。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含日志及真实截图，待独立复核。
