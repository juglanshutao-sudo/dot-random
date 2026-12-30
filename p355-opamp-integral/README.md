# 运放积分波形台
理想反相运放积分器vₒ(t)=vₒ(0)−∫vᵢ/(RC)。正弦输入 A sin(2πft)与DC，积分用A sin²(πft)/(πf)+DC·t，降低近零消减。方波从正半周开始，周期内分段三角积分，跳变处输入按右连续、斜率为右侧值，积分输出连续。用周期数作观察横轴，0–4周期。允许不受限的数学输出，不模拟电源、限幅、带宽和实际硬件，不能用作接线建议。
公开需求：Rice 各波形积分实验任务 https://www.ece.rice.edu/~jdw/242_lab5/exp5.2.html
MIT运放积分器与初值 https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/5bc88e4af14bc9c72e63f48cd2a44613_23_op_amps2.pdf#page=11
UTK 课程积分器方程及初始电容电压 https://web.eecs.utk.edu/~mjr/ECE201/PresentationSlides/Ch7LectureSlides.pdf#page=23
V0红、V1解析及分段公式、V2波形图、V3真实离线双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
