# 同名端能量镜
两理想线性耦合电感，同名端流入电流为正，M为非负大小。串联i2=±i1，L±=L1+L2±2M；独立激励磁能正半定要求M≤√(L1L2)。4ε×边界尺度容差只接受机器舍入范围，并显示被钳制情形。反磁与磁能用非负因式形式避免相消。输入mH，能量J。非真实硬件绕组或电气安全设计。
公开需求及核实参照：
- UTK ECE202 L42 dot convention与耦合系数：https://web.eecs.utk.edu/~dcostine/ECE202/Spring2020/lectures/L42_slides.pdf#page=2
- OSU Ximera magnetic coupling，串联不同同名端的助磁反磁图和公式：https://ximera.osu.edu/electromagnetics/electromagnetics/changingEMFields/digInCoupling
- UPRM hosted Fundamentals of Electric Circuits Fig13.6 series aiding/opposing：https://ece.uprm.edu/~jrosado/oldexams/4075/Materiales/Fundamentals%20of%20Electric%20Circuits%20%28Alexander%20and%20Sadiku%29%2C%204th%20Edition.pdf#page=592
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证待独评。
