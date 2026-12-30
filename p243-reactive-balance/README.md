# 无功矢量对照
单相理想正弦源固定RMS电压，负载有功P、感性Q固定；理想并联电容无功Qc=ωCV²，其自身有功0。Qnet=Q−Qc，S=sqrt(P²+Qnet²)，源电流= P/V−jQnet/V。相位超前/滞后，4ε×无功尺度容差内标平衡但保留原Qnet。数学抵消按钮仅理想课堂数值，不是现实器件设计、选型、接线或安全指南。
公开需求及核实参照：
- NJIT ECE449 Lab2，功率三角及功率因数补偿实验：https://ecelabs.njit.edu/ece449/lab2.php
- HMC E84 Real and Reactive Power，理想并联补偿：https://pages.hmc.edu/ruye/e84/lectures/ch3/node20.html
- Michigan Tech EE5220 lecture 16，补偿前后无功图解：https://pages.mtu.edu/~bamork/ee5220/5220_L16.pdf#page=3
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证。
