# 二极管交点实验台
理想Shockley公式 I=IS·expm1(V/a) 与串联电阻方程 V+RI−Vs=0。单调严格递增，根被0和Vs夹住；最多180次二分或浮点端点重合，输出电阻回路残差。极端正指数的中间试算可能溢出为正无穷，二分仍缩小上界，返回有限工作点。正反向均保留符号，反偏忽略击穿、寄生、自热。局部图采用相对工作点偏差而非绝对轴，二极管差量用指数乘expm1避免相消，数值根残差保留。禁止用于真实设备或接线判断。
公开需求：NJIT二极管负载线实验要求 https://ecelabs.njit.edu/ece291/lab9.php
Michigan 课程二极管模型与负载线交点 https://eng100.eecs.umich.edu/lec7/index.html
Auburn 微电子课程Shockley关系及模型边界 https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html
V0先红；V1单调二分与残差；V2局部图；V3实际双宽零源/逆向/边界测试。复现 node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
