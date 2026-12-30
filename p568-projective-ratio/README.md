# P568 射影交比尺 v0.1.0
需求：透视投影中距离与角度不保，却能用有向交比作共线点匹配；对照有限坐标与齐次形式有助理解极点。
参考（检索核实）：
- https://morpheo.inrialpes.fr/people/Boyer/Teaching/M2R/geoProj.pdf — P1齐次矩阵及交比
- https://www.cs.cornell.edu/courses/cs4670/2013fa/lectures/lec17_svm2.pdf — 透视投影不变量
- https://ugweb.cs.ualberta.ca/~vis/courses/gradCompVis12/lectures/Proj3D2006.pdf — 计算机视觉射影几何
四点标签任意次序但须互异，原有向交比(A−C)(B−D)/[(A−D)(B−C)]，齐次用对应2×2行列式替代差。仿射图 y=(ax+b)/(cx+d)，极点或近极点 |cx+d|<1e−8 隐藏有限坐标；齐次比仍可算。拒绝 |ad−bc|<1e−8、近重合点、病态分母等；界内数值演示，非任意病态精度承诺。两尺独立线性归一，标签靠近可查表。
V0 模块缺失红测；V1 实现；V2 1325组非奇异随机整数矩阵/四点验证齐次比对有限差公式、倒数变换真极点、奇异与重复拒绝；V3 真实 Chromium双宽度有限、极点、奇异、重复、清陈旧、无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
