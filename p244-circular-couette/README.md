# 同轴剪切环
稳态、轴对称、纯周向、同轴圆柱，无滑移牛顿流体，忽略端部效应。vθ=Ar+B/r，B=(Ωi−Ωo)ri²ro²/(ro²−ri²)。角速度用边界加权差稳定计算且精确返回壁值，τrθ=−2μB/r²，流体对内壁Ti=−4πμLB，外壁相反，黏性耗散为 −(TiΩi+ToΩo)≥0。薄隙浮点容差不大于8ε×半径尺度。数学纯周向解不保证实际稳定，Taylor涡、湍流、环境及实际安全都不作判断。
公开需求及核实参照：
- Michigan Tech Fluid lecture Example4 Torque in Couette Flow，粘度实验扭矩课堂题：https://pages.mtu.edu/~fmorriso/cm310/lectures/2019%20fluids%20lecture7%20old%2008-09.pdf#page=20
- UT Austin Taylor-Couette，有符号等反扭矩和固体转动：https://farside.ph.utexas.edu/teaching/336L/Fluidhtml/node137.html
- Penn State ME320 两同轴圆柱间牛顿流体边界例题：https://www.me.psu.edu/cimbala/me320/Lesson_Notes/Fluid_Mechanics_Lesson_11D.pdf#page=3
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
