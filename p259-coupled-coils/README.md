# 同名端能量镜
两理想线性耦合电感，同名端流入电流为正，M为非负大小。串联i2=±i1，L±=L1+L2±2M；独立激励磁能正半定要求M≤√(L1L2)。对可表示Number的最短往返十进制值，以BigInt统一尺度精确比较L1L2与M²；严格区别正定、退化、超界。反磁与磁能用非负因式形式避免相消。输入mH，能量J。非真实硬件绕组或电气安全设计。
公开需求及核实参照：
- UTK ECE202 L42 dot convention与耦合系数：https://web.eecs.utk.edu/~dcostine/ECE202/Spring2020/lectures/L42_slides.pdf#page=2
- OSU Ximera magnetic coupling，串联不同同名端的助磁反磁图和公式：https://ximera.osu.edu/electromagnetics/electromagnetics/changingEMFields/digInCoupling
- UPRM hosted Fundamentals of Electric Circuits Fig13.6 series aiding/opposing：https://ece.uprm.edu/~jrosado/oldexams/4075/Materiales/Fundamentals%20of%20Electric%20Circuits%20%28Alexander%20and%20Sadiku%29%2C%204th%20Edition.pdf#page=592
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证待独评。

v0.1.1：十进制BigInt边界及磁能平方完成式 W=0.0005/L1[(L1 i1+M i2)²+(L1L2−M²)i2²]，在十进制规范输入上精确形成平方与行列式，再转换浮点；.001/.081/.009、9/−1精确满耦合且能量0，略低正定、略高拒绝。“趋近满耦合”若平方根不可用十进制精确表示，取可表示的不超界近似并标记仍正定。不保证超出Number解析精度的输入字符。原红证据、7/7及真实双宽回归保留。
