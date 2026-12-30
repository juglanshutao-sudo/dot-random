# 梯杆接触力图
直接打开 index.html。均匀刚杆、光滑墙、粗糙水平地面、集中竖直载荷。底端取矩，R=(W/2+Pq)cot θ；N=W+P；f=R；检测 f≤μN。浮点边界容差为8ε×力尺度。仅静态课堂模型，不适用于实际梯子、高空或工程安全。约束不满足时箭头仍显示假设静止所要求的力，并非真实滑动过程。
公开需求及三参照（已检索正文）：
- UT Austin worked example 10.3 均匀梯杆加人重的力矩题：https://farside.ph.utexas.edu/teaching/301/lectures/node133.html
- Harvard Natural Sciences Lecture Demonstrations，梯杆平衡力课堂演示：https://sciencedemonstrations.fas.harvard.edu/presentations/leaning-ladder
- Texas Tech statics torque unit，地面法向、摩擦、光滑墙、平衡方程：https://www.phys.ttu.edu/~batcam/Courses/semester%201/Readings/UNIT%2006%20READING%20A%20STATICS%20AND%20TORQUE.htm
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。V0手算/边界，V1受力图，V2摩擦检验，V3实际浏览器。作者验证待独评。

v0.1.1：编辑任意参数立即隐藏旧约束结果，提示待重算。新增实际浏览器红→绿回归（μ从0.4改0，未点计算不得保留旧满足结论），1440/320均通过。
