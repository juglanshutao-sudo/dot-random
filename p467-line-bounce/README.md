# 传输线阶跃回波簿 P467
开 index.html 离线。仅理想无损传输线、零初态、纯电阻边界、单个理想低压阶跃的课堂数学工具，而非真实电路、天线或电源操作。
- Virginia Tech [Time Domain Bounce Diagram for Lossless Lines and Resistive Discontinuities](https://courses.ece.vt.edu/ece3105/chp2_lssn5.html) 课堂真实需求，反射系数与阶跃初始系数。
- UT Knoxville [ECE341 Bounce Diagram](https://web.eecs.utk.edu/~ggu1/files/ECE341Notes_12_BounceDiagram_Fall21.pdf) 格图端点到达。
- RPI [General Comments on Lossless Transmission Lines](https://hibp.ecse.rpi.edu/~connor/education/Fields/F09/Some%20General%20Comments%20on%20Lossless%20Transmission%20Lines.pdf) 波叠加与源端/负载端反射。
输入 Vs 0–5 V，Z0 10–200 Ω，Rs/Rl 0–1e6 Ω（零=短路），可独立选开路（源断开时无初始激励），τ 1–100ns，K1–10。每个往返为2τ，表中 t=0 发射、奇数时间到负载、偶数时间回源。双端电压为各到达的入射与反射增量累计。若无激励，始终0；若 |ΓsΓl|<1 有衰减，最终共同电压是理想直流分压，开路负载为 Vs；若 |ΓsΓl|=1且有激励，未承诺共同直流极限。两端短路是数学理想极限，未模拟电流或真实电源限制，不得当真实设备安全。零反射仍显示为0的数学事件。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
