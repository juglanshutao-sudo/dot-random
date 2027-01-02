# P884 热流账簿：理想热电单元

直接打开 `index.html`。双端温度、正/负电流、Seebeck系数、电阻和热导可调；箭头表示有符号的热功率和电功率，曲线显示固定温度条件下 A 端吸热量随电流变化，熵产生与第一定律残差可复算。

## 公共资料及需求依据
- Northwestern University [Thermoelectrics at NU-MSE](https://thermoelectrics.ms.northwestern.edu/thermoelectrics/engineering.html)，讨论 TEC 电荷携热、导热损失、固定温差下的 Q 和 COP 曲线，支撑实际热电现象的教学及模型对照需求。
- MathWorks [Peltier Device](https://www.mathworks.com/help/sps/ref/peltierdevice.html)，官方模型给出两端热流、Seebeck电压、电阻热和能量平衡符号；本项目 B 端正方向与文档的流入设备正方向相反，所以明确标注。
- *Equivalent model optimization with cyclic correction approximation method considering parasitic effect for thermoelectric coolers* [Scientific Reports, DOI](https://doi.org/10.1038/s41598-017-16261-0)，原始研究给出 Qc、Qh、Pe 三个稳态功率关系，并提醒寄生未被简单模型覆盖。
- *Peltier Supercooling with Isosceles Current Pulses* [原始研究 DOI](https://doi.org/10.1149/2.0391712jss)，解释Peltier、Joule、Fourier三项及瞬态和稳态的区别。此项目仅固定温度稳态；不模拟瞬态脉冲、超冷或真实控制。

## 模型
定义 Qa 正为热量从热库 A 进入模块，Qb 正为模块对 B 放热，P 正为电能流入模块。T 用 K，α用 V/K（UI mV/K）。理想固定α、R、K：
Qa=αT_A I−I²R/2−K(T_B−T_A)；
Qb=αT_B I+I²R/2−K(T_B−T_A)；
V=RI+α(T_B−T_A)，P=VI=Qb−Qa；
热库熵产生 Qb/T_B−Qa/T_A=I²R(1/T_A+1/T_B)/2+K(T_B−T_A)²/(T_A T_B) ≥0。
A/B是端口名，不凭端口名判断热端温度高低。若 I=0，则导热且 P=0；反向电流可以反向搬热；COP 只在 Qa>0 且 P>0 时给出吸热比，若 T_A<T_B 为对应冷端的制冷 COP。最大 Qa 在固定温度、无限制的数学模型中 I=α T_A/R（若该点超显示范围则不假装可达）。不适合作真实材料或散热设计依据；电源、材料及温度依赖、热接触、噪声、瞬态、安全限值均不在此模型。

## 测试
node test.cjs 先红后绿，14691 项数值检查通过：第一定律、熵的显式非负解、极限、COP定义和抛物线最大值，最大数值比较误差 3.55e−14。node build.cjs 复建；node dom_smoke.cjs 使用简化模拟 DOM 验证按钮/输入与输出更新，不代替浏览器。CHROME_BIN=/path/to/chromium python browser_test.py 可运行真实 1440/320 离线检查；作者环境浏览器启动受限，未声称实际截图和布局验收通过。
