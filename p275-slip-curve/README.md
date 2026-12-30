# 异步转矩滑差谱
三相理想感应电机同步转速ns=120f/p，总极数p偶数，nr=(1−s)ns，转子频率绝对值|s|f。简化等效模型忽略定子电阻、保持等效电压和电抗不变，T/Tmax=2(s/sb)/(1+(s/sb)²)；sb表示数学最大转矩滑差，给定而非器件设计。正滑差电动，负滑差发电符号，同步为0，起动s=1。实际有限范围内数学峰值可能未出现。仅理论归一化，不涉真实电机运行、接线、控制、安全。
公开需求及核实参照：
- Utah ECE3600 induction notes，同步速、滑差、起动、最大转矩曲线：https://my.ece.utah.edu/~ece3600/Notes_Induction_Motors_F10.pdf#page=1
- Iowa State EE303 Module B2 忽略Rth简化最大转矩：https://home.engineering.iastate.edu/jdm/OldClasses/ee303_spring2019/EE.PSE.PE2.pdf#page=11
- MIT Electromechanical Dynamics Ch4，峰值转矩与转速曲线：https://ocw.mit.edu/courses/res-6-003-electromechanical-dynamics-spring-2009/cadf4356562aa1bf2a843d40632d38aa_chap04_sec_emd.pdf#page=35
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
