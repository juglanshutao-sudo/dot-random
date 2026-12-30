# 构型边界图册
5个原创整数凸多边形，任意两形组合、平移整数−15…15。全部顶点对和→单调链精确整数凸包，去重共线；普通和A⊕B及构型障碍A⊕(−B)。闭边界接触也视碰撞，工作空间以独立SAT检，两者实际对照；25形对×31²平移逐点验证，端点接触和分离。只处理固定姿态凸平移，不提供实际安全结论。纯SVG导出右图。
- [Illinois Robotic Systems](https://motion.cs.illinois.edu/RoboticSystems/GeometricMotionPlanning.html) 平移构型障碍。
- [Tel Aviv CGL](https://www.cgl.cs.tau.ac.il/projects/minkowski-sums/) Minkowski和与机器人规划研究。
- [Harvey Mudd CS154 assignment](https://www.cs.hmc.edu/courses/2003/spring/cs154/assignments/short5.html) 凸形障碍膨胀教学需求。
V0先红矩形和、接触、25×961对照；V1凸包/SAT；V2双图可调形/位置/SVG；V3真两宽接触分离和SVG解析。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。
