# 圆环极惯性矩尺 P515
离线打开 index.html。几何截面极惯性矩的薄环误差，与已收录P68分段扭转不同，本项目仅处理同心截面面积积分，不涉及转矩/变形/结构设计。
- Penn State [Polar Area Moment ring example](https://mechanicsmap.psu.edu/websites/A2_moment_intergrals/A2-6_area_moment_intergral/pdf/PolarAreaMoment_WorkedExample2.pdf) 真实积分习题。
- Arizona [Deflections under loading](https://wp.optics.arizona.edu/optomech/wp-content/uploads/sites/53/2016/08/14-deflections-under-loading-1.pdf#page=4) 圆形/空心/薄壁截面惯性矩表达。
- Cornell [Polar moment definition](https://courses.cit.cornell.edu/virtual_lab/chalktalks/theory/6.shtml) 面积积分及实心圆公式。
- FIU [Polar Moment of Inertia](https://web.eng.fiu.edu/LEVY/images/EMA3702/EMA3702%20handouts.pdf#page=111) 圆环极坐标积分。
R=1–1000 mm、q=t/R=.001–1。面积2πrmt准确；J的差四次幂采用因式分解以避免极薄环消减。展开得薄环近似2πrm³t+修正π/2 rm t³，修正正值，故平均半径薄环低估；对照外半径直接代入是错误近似且高估。实心极限q=1时薄环误差-50%，外半径误用+300%。q=0不允许实体截面，曲线0只表示误差趋零的极限。独立复合Simpson径向积分2π∫ρ³dρ测试等式；J单位mm⁴而非质量惯性矩。无实际轴件应用、安全或载荷计算。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
