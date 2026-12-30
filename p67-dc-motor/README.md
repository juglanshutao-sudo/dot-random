# P67 电机双域实验台
双击 index.html 即可离线实验。固定磁场、线性永磁直流电机简化模型，纯教学模拟，不接设备、不作现实控制、选型或安全认证。

## 已核实参照与需求
- [University of Michigan CTMS: DC Motor Speed System Modeling](https://ctms.engin.umich.edu/CTMS/index.php?example=MotorSpeed&section=SystemModeling)：电枢电压与转速、电枢电流耦合的两状态模型。
- [University of Michigan CTMS: DC Motor Speed System Analysis](https://ctms.engin.umich.edu/CTMS/index.php?example=MotorSpeed&section=SystemAnalysis)：公开教学实验明确要求研究电压阶跃响应和稳态速度/响应时间。
- [MathWorks: DC Motor](https://www.mathworks.com/help/simscape-electrical/ref/dcmotor.html)：反电势、转矩、速度与损耗的模型定义。

## 模型
L di/dt=V−Ri−Kω；J dω/dt=Ki−bω−T。SI中转矩与反电势常数共用K，恒定电压V及外力矩T在t=0阶跃，初始i、ω=0。T的正号表示沿选定轴正向的反力矩，而不是自动与转向相反。Tω可能为负（外负载输入机械能），负输入/回馈是理想数学现象。

稳态 i∞=(bV+KT)/(Rb+K²)，ω∞=(KV−RT)/(Rb+K²)。默认 R2,L.1,J.02,b.01,K.1,V12,T.05，i∞=4.166667A，ω∞=36.666667rad/s。瞬态求闭式 x(t)=(I−exp(At))x∞，A=[[-R/L,−K/L],[K/J,−b/J]]；按判别式分别采用双实根、共轭复根、重根公式。实根用稳定指数表达以避免 exp(负数) 与 cosh(大数) 的 0×∞。直接对照独立小步RK4与去耦指数解。瞬时守恒 Vi = Ri²+bω²+Tω+L i di/dt+Jω dω/dt，显示残差。浮点误差可能非零。

参数限 R∈[.01,100]Ω、L∈[.001,10]H、J∈[.001,10]kg·m²、b/K∈[0,10]、V∈[-100,100]V、T∈[-10,10]N·m、t窗∈[.01,60]s，且 Rb+K²≥1e−8，避免无唯一稳态及病态边界。未模拟 PWM、换向器、电源限流、温升、负载随速度变化、非线性摩擦、磁饱和等；解析采样点801，长时间窗可能遗漏显示极短的瞬态，缩短窗口了解快 dynamics。

## 实际迭代
V0：先用初值/稳态、独立RK4、去耦、负源及无效输入测试，失败后实现并通过。V1：物理路径图与两条曲线、选时刻。V2：电枢/机械功率和瞬态储能率交叉验算、稳态虚线。V3：真实入口测试反转、零源、解耦、输入空值失效、时间滑块及移动界面。日志/截图 evidence 中。
`node build.cjs`；`node --test test.cjs`（6/6，包括三种解析轨迹同RK4对照）；`CHROME_BIN=/path/to/chromium python browser_test.py`。待独立复核。

v0.1.1：仅调整图表刻度显示。最后刻度使用准确的最小端点；相对于图表跨度<1e−12的绘图刻度按零显示（不修改求解数值），科学计数与4位有效数格式，扩大左右边距，零输入曲线使用对称刻度。真实Chromium增加底刻度为0与SVG文字边界检查，先失败后通过（evidence/axis-red.txt）；模型单元测试重跑，重新保存双屏截图。
