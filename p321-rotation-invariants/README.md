# 刚体守恒漂移台
理想无外力矩体坐标主轴系，Euler 方程 I_i ω̇_i = (I_j−I_k)ω_jω_k（循环）。能量 E、空间角动量的长度平方 L²守恒；体坐标分量一般不守恒，不重建姿态。显式Euler每步1次导数，经典RK4每步4次；这里同样T与N而非相同计算量。非有限/绝对值过1e6时停止并且只统计保留轨迹。惯量1–10且满足三角不等式，初始速度至少一项绝对值≥.001，T=.1–20,N=10–10000。无外力矩理想模型。
固定T=10，4个已列出初值/惯量×5步数×2方法=40轨迹，保存每步体坐标及相对不变量漂移。一般非对称例case0 N=20，Euler最大能量相对漂移0.63846，RK4为1.578e−5；N=500时分别0.01732及2.911e−11。case3主轴初值两者严格零，是不能普遍宣称RK4总优的反例。45位精度独立Taylor系数递推复算端点（每步20阶100步与22阶200步，4例最大相差1.61e−35），oracle.json保留端点误差而非仅守恒。真实实验非性能基准，也不能推断任意刚体或时间尺度的稳定/收敛。
公开需求：MIT机械动力学课程练习与刚体转动方程 https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/pages/finding-equations-of-motion-for-rigid-body-rotation/
UT Austin 无外力矩Euler及不变量 https://farside.ph.utexas.edu/teaching/336k/lectures/node68.html
UCSD 主轴转动稳定性（含中间主轴扰动） https://hepweb.ucsd.edu/ph110b/110b_notes/node35.html
复现 node --test test.cjs；node experiment.cjs；python oracle.py（mpmath）；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证不是独立评审。V0失败日志、V1模型测试、V2原始轨迹与高精度复算、V3两宽截图及实际交互记录。
