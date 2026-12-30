# P164 水头三站图
双击 index.html 离线。理想不可压稳态管流、Bernoulli与连续方程教学。
## 真实核实参照及需求
- [UT Knoxville Dynamics of ideal fluids](https://labs.phys.utk.edu/mbreinig/phys221core/modules/m8/ideal_fluid_dynamics.html)：连续方程 A v=Q 及能量关系。
- [UCLA Bernoulli's Equation](https://dbauer.physics.ucla.edu/5b/12-bernoulli/)：变径管流压强、速度及教学例题。
- [UT Austin CE319F Lab4 Bernoulli](https://caee.webhost.utexas.edu/prof/kinnas/319LAB/Lab/lab%204-Bernoulli%27s%20equation/4-Bernoulli.htm)：实际公开实验要求测量收缩/扩张流道总水头、压强水头，明确EGL/HGL定义，构成教学需求。
## 模型
给定Q（L/s换成m³/s）、ρ、g，三站圆管直径D与高程z、入口绝对压强p1（kPa）。整个模型假定同一流线上的稳态、不可压、无黏损、无外部功输入；截面均匀速度近似。A=πD²/4,v=Q/A，H=p/(ρg)+z+v²/(2g)。H由入口固定，站位和两线由局部D,z计算：EGL=H，HGL=p/(ρg)+z，速度头=EGL−HGL。直径及高程在等距站位索引0…2线性插值，非真实管路长度和流场。图中中线高程及管宽独立按比例示意；不求几何损失。各段绝压 p(z,D) 是线性高程项加 −常数·D^-4，沿插值段为凹函数，故检查两个端点即可验证其最小值大于0。若任一站绝压≤0，显示数学结果但明确模型不具物理可行性；绝压为正并不保证无汽蚀（实际需比较该液体饱和蒸气压）、气体析出、流动稳定或真实安全。图采用绝压水头，不是大气为0的表压水头。
默认Q10 L/s,D1=.2m,D2=.1m,D3=.2m,z皆0，喉部速度4倍，绝压降低，理想扩张后速度和压强复原；Q=0则静液，抬高2m的压强降低19.62kPa（ρ1000,g9.81）。范围Q0–50L/s，ρ100–2000kg/m³，g .1–20m/s²，p1 1–1000kPa(绝压)，D .02–2m，z ±20m。非真实液压管设计，不包括管摩擦、局部损失、泵、湍流、气蚀/汽泡、温度相变、管材、结构承载、实际压力设备选型或安全保证。
## V0–V3实际执行
V0六项测试先失败后实现连续方程、能量头与边界，修正作者测试变量遮蔽后6/6。V1管截面高程示意、HGL/EGL及站位滑块；V2逐站压强/速度/压强头和速度头及残差；V3真实离线Chrome喉部/抬高/静液/预测不可能绝压/非法输入，1440及320宽。node build.cjs；node --test test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含日志和真实双宽截图，待独立复核。
