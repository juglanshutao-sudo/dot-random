# 渐开线展线图
单条圆渐开线纯几何，rb=rp cos αp，展角t，x=rb(cos t+t sin t), y=rb(sin t−t cos t)，基圆切点(rb cos t,rb sin t)，展线长度rb t，局部压力角atan t，极角t−atan t；节圆点展角tan αp。曲线与参考节圆交点超域不绘，按钮明确保留当前点。无完整齿形、齿数、模数制造参数、干涉或负载设计，不作真实机械设计。
公开需求及核实参照：
- MIT FUNdaMENTALs Topic6 Gears Involutes 展线几何教学：https://pergatory.mit.edu/resources/FUNdaMENTALs%20Book%20pdf/FUNdaMENTALs%20Topic%206.PDF#page=26
- MIT OCW 2.611 gear geometry 参考角和基圆展线：https://www.ocw.mit.edu/courses/2-611-marine-power-and-propulsion-fall-2006/0cf4f32cc8e19e5f2db132701f54e475_25gear_geometry.pdf#page=1
- CMU mechanisms chapter7 involute curve tracing and base circle：https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt7.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证。
