# 明渠比能双根
矩形断面，正流量，静水压力、均匀速度（α=1），比能相对渠底。无量纲 z=y/yc 后 E/yc=z+1/(2z²)，临界1.5。双根分别单调区间二分，近临界以等价差值 (z−1)²(2z+1)/(2z²) 与 E/yc−1.5 比较避免大数相消，8ε乘尺度内判数值临界。给定根回代实际比能和Fr。Q=0静水不在双根模型；替代水深不是水跃共轭水深。非实际水工、安全或设计结论。
公开需求与核实参照：
- FIU Hydraulic Engineering open channel lecture，临界水深比能曲线：https://web.eng.fiu.edu/arleon/courses/Hydraulic_engineering/Lectures/open_channel.pdf#page=14
- Iowa 53-071 specific energy handout，矩形明渠临界与不同水深：https://user.engineering.uiowa.edu/~cfd/pdfs/53-071/spec_energy_handout.pdf#page=2
- ASU CEE341 lab manual，明渠流态及两关联水深实验教学：https://www.public.asu.edu/~lwmays/classes/cee341/manual.pdf#page=40
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。

v0.1.1：临界/无根示例按钮先计算目标E并验证合法区间及实际状态；不能在当前b,Q及E范围演示时，不改变用户输入，重新显示当前E结果并明确提示。b=100,Q=.001,E=10000的两按钮实际双宽红→绿回归，模型与原数值未改。
