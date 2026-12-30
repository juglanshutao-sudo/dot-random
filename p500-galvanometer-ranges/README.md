# 表头量程双变换 P500
打开 index.html 离线。仅理想直流线性检流表头、并联分流、串联倍压数学题，不提供实际仪表组装或测量指导。
- OpenStax [DC Voltmeters and Ammeters](https://openstax.org/books/college-physics-2e/pages/21-4-dc-voltmeters-and-ammeters) 解释理想表头与分流/倍压的真实课程需求。
- Southern Connecticut [Physics Laboratory Manual theory](https://physicsprc.southernct.edu/docs/newloydlab31.pdf#page=2) 理论量程与KCL/KVL。
- NIT Tiruchirappalli [Physics lab manual](https://www.nitt.edu/home/academics/departments/physics/programmes/BTech/PhysicsLabManual-2019-20.pdf#page=29) 表头量程公式。
Ig=1–1000μA，Rg=10–1000Ω，目标I=.001–100mA，V=.00001–5V，读数比例0–100%。目标不得低于裸量程；相对1e−12数值容差内视为等裸量程，使用裸值进行后续计算。分流 Rsh=IgRg/(I−Ig)，I=Ig时省略支路；串联电阻 Rs=(V−IgRg)/Ig，V=IgRg时附加电阻为0。RA=IgRg/I、RV=V/Ig。两种等效各自独立数学条件下读数比例相同，检查直流KCL/KVL与标称表头。非实际元件选择、仪器测量、设备保护/安全，未模拟功率额定、温升、冲击、线性误差、真实负载。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。

电压输入范围在端点使用1e−12相对容差归到端点，以容纳裸表头乘法舍入；量程下界仍单独检查。
