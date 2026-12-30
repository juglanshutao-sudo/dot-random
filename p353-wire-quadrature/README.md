# 有限线段磁场求积
理想线段沿+x，中心原点，观察P=(x,y), y>0；Bz=μ₀I/(4π)∫y/(u²+y²)^(3/2)du，u=源点横坐标−x。采用μ₀/(4π)≈10⁻⁷ SI；解析原函数u/(y√(u²+y²))，同号远区差值用有理化避免相消。中点、复合梯形同N、Kahan求和。零电流绝对误差0、相对误差无定义。有限直线段贡献而非完整稳恒电路，不涉及真实设备或器件设计。
3长度×3观察投影位置×4高度×5分段数=180真实求积比较，36几何采用55位mpmath直接积分独立核验解析参照。完整结果见 evidence/experiment.json、summary.csv、oracle-tests.txt。近线段峰值可能被粗网格遗漏；某些位置存在误差抵消，不能泛化某法始终优。复现 node experiment.cjs；python oracle.py；node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
公开需求：Rose-Hulman PH317有限线段作业 https://www.rose-hulman.edu/~wagner/ph317/homework_solutions/hw2.html
Maryland有限直线Biot-Savart课程 https://www.physics.umd.edu/courses/Phys270/Jenkins/Lecture_part1.pdf#page=4
Oregon State矢量微积分有限电流线段 https://paradigm.physics.oregonstate.edu/GSF/wire.html
