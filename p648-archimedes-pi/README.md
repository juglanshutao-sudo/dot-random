# P648 割圆逼近台 v0.1.0
需求：学习 π 与圆周的确定性夹逼，区别随机蒙特卡洛；通过内接、外切多边形从几何理解上下界收敛。
实际检索参考：
- https://mathworld.wolfram.com/ArchimedesRecurrenceFormula.html — 加倍调和与几何平均递推
- https://sites.math.rutgers.edu/~zeilberg/EM22/archimedes.pdf — 数值分析与96边历史界
- https://mathshistory.st-andrews.ac.uk//HistTopics/Pi_through_the_ages/ — 方法历史
- https://pages.uoregon.edu/ddugger/area_and_volume2.pdf — 六边形教学及96边界
单位圆 L₆=3、U₆=2√3，U₂ₙ=2LU/(L+U)，L₂ₙ=√(L U₂ₙ)，从0到10次倍增，界差和中点估计、全部递推表；图按实际边数绘制，两多边形高n视觉重叠正常；计算界不调用π，三角函数只用于绘图。双精度非定向舍入，教学比较非机器严格区间证明。
V0 模块缺失红测；V1 递推；V2 11档独立直接三角半周长比较，最大差8.88e−16，L上升U下降、96边历史分数夹逼、非法档拒绝；V3 实际 Chromium1440/320全部11档验证实际SVG顶点数6144顶层、上一轮及96按钮无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
