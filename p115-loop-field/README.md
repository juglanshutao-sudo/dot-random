# P115 环流轴场图
双击 index.html 完全离线。理想同轴圆环/线圈轴线磁场教学。
## 已核实参照及需求
- [OpenStax University Physics 2: Magnetic Field of a Current Loop](https://openstax.org/books/university-physics-volume-2/pages/12-4-magnetic-field-of-a-current-loop)：Biot–Savart积分、轴上合场、多个环正负叠加。
- [IIT Lab9: Biot-Savart Law with Helmholtz Coil](https://www.iit.edu/sites/default/files/2019-11/lab_9_biot-savart_law_with_helmholtz_coil_f14.pdf)：真实公开物理实验要求研究圆环轴上场与右手规律。
- [Georgia State University HyperPhysics: Helmholtz Coils](https://www.hyperphysics.phy-astr.gsu.edu/hbase/magnetic/helmholtz.html)：同轴两圆线圈的轴线场叠加。
## 模型
真空近似μ₀=4π×10⁻⁷ T·m/A，细圆环半径R，N匝均视作重合、相同电流I。轴线z处 B_z=μ₀ N I R²/[2(R²+(z−z₀)²)^(3/2)]。I正表示从+z端看逆时针，场沿+z；负则反向。单中心z₀=0；双环中心 −d/2,+d/2。厘米换成米，结果T转μT；每项按方向带符号叠加，若恰好相消为零则无方向。默认单环R10cm,I2A,N1中心 12.56637μT；同心同向两环为两倍，若等半径等匝数电流反向且位置对称则原点为零。曲线401均匀点，非轴场/场线未计算。环的侧图是几何示意，横纵独立缩放；中心重合时图上不同椭圆宽度只是区分两环，实际同平面。
R1/2 1–50cm、I ±10A、N1–100整数、间距0–100cm、绘图/观测范围1–200cm（±）。第二线圈输入在单环模式仍验证，但忽略其贡献。μ₀为教科书近似；不模拟线圈有限截面、材料、发热、外场、供电、感应、非轴场、设备控制或现实设计安全。
## V0–V3 实做
V0六项先红后绿测试（中心、对称、远场下降、正负、重合加倍、异向抵消、非法）。V1同轴几何、观测滑块及各项曲线；V2原点贡献与有符号方向；V3实际离线Chromium三预置、反向场、非法与390px；双宽截图实测。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。证据 evidence，待独立复核。
