# 双T频率凹口
理想被动匹配双T，零源阻和开路输出。两个T分别为R/R/2C与C/C/R/2。H=(1−x²)/(1−x²+j4x)，高频以x²归一化保稳定。精确x=1幅度0，phase/db是null且界面分别显示无定义/−∞。对数频率比展示幅度与相位、DC可单独计算；不涉及负载、容差、真实电路硬件。
公开需求与核实参照：
- CU Boulder Lab3 Filters，被动滤波、幅相与陷波教学需要：https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab3/
- HMC E84 Twin-T notch，开路输出与陷波传函：https://pages.hmc.edu/ruye/e84/lectures/ch6/node4.html
- University of Denver Electronics15，双T并接低通/高通及增益相位：https://mysite.du.edu/~etuttle/electron/elect15.htm
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独立评审。
