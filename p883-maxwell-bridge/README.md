# P883 寻零桥：Maxwell 感抗测量台

直接打开 `index.html`。观察开路检测电压、节点 A/B 相量和 R₄、C₄ 反求值；改变模拟未知线圈和频率，手动找零或按钮演示理论平衡。与 P163 的直流电桥/P516 的文氏选频不同，本项目是标准电阻、电容的交流复数零差测量。

## 公共资料及需求
- IIT Roorkee Virtual Labs [Maxwell's Bridge 理论](https://elms-iitr.vlabs.ac.in/exp/maxwells-bridge/theory.html) 给出复数平衡和频率无关性的方程。
- IIT Kharagpur Virtual Labs [Measurement of Self-Inductance by Maxwell's Bridge](https://asnm-iitkgp.vlabs.ac.in/exp/measurement-self-inductance/theory.html)，用已知电容和电阻测量未知线圈，公开教学实验本身即有实际学习需求。
- SLIET [Electrical Measurement Lab manual, Experiment 10](https://eie.sliet.ac.in/files/2021/04/Electrical-Measurement-Lab-by-SK-Final.pdf#page=37)，独立的院校测量实验说明。
- IIT Kharagpur [自测题](https://asnm-iitkgp.vlabs.ac.in/exp/measurement-self-inductance/posttest.html)，练习正/虚部平衡与已知/未知参数换算。借鉴公开知识，不照搬试题或图。
模型是纯电路教育，不连接任何设备或电源、没有实验仪器操作提示。

## 拓扑与公式
上端理想 1V RMS，底端为地；左上 Zx=Rx+jωLx，左下 R2=1000Ω；右上 R3=1000Ω，右下 Zp=R4/(1+jωR4C4)。两中点 A 与 B 之间为开路理想高阻检测，非短路。Va=R2/(Zx+R2)，Vb=Zp/(R3+Zp)，Vd=Va−Vb。若 Zx·Zp=R2R3，则检测电压为零，分离实/虚部获 Rx=R2R3/R4，Lx=R2R3C4。频率为正（不能用直流确定感抗），相量统一 RMS、源相角0；接近0的差动节点相角无定义。输入C4用 μF，Lx用mH，模型内部用 F/H。反求值未到零点时不代表测量成功。

真实线圈寄生、源及检波器有限阻抗、频率依赖、桥元件误差、Q适用性局限与校准均未模拟。不可替代实际仪器。 
## 测试
node test.cjs 先红后绿，3602 项数值检查通过：分离的节点导纳 oracle、复数平衡、扫频和异常边界，最大比较差 3.33e−16。node build.cjs 生成单文件；node dom_smoke.cjs 模拟 DOM 输入及按钮、无效C4后清除旧结果和恢复；这不是实际浏览器。CHROME_BIN=/path/to/chromium python browser_test.py 是实际 1440/320 离线检验入口。当前作者浏览器进程受限，未声称实机布局或截图通过。
