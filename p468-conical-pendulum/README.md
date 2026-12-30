# 圆锥摆双视图 P468
离线打开 index.html，理想小球在水平圆周中运动的动力学与几何课堂模型。
- UT Austin [The conical pendulum](https://farside.ph.utexas.edu/teaching/301/lectures/node88.html) 题目几何、向心分力和角速度。
- NJIT [Physics111 lecture09 p16](https://web.njit.edu/~binchen/phys111/LectureNotes/Physics111_lecture09.pdf#page=16) 明确求速度、加速度、周期的实际课程要求。
- Iowa State [Conical Pendulum](https://learning.physics.iastate.edu/conical-pendulum) 竖向与横向分力教育需求。
- TAMU [conical pendulum lecture](https://sibor.physics.tamu.edu/wp-content/uploads/sites/15/2022/02/lecture6HASverson42.pdf#page=12) 周期题。
L=.1–10m，m=.01–10kg，θ=1–80°，g=9.81。侧视和俯视统一长度标尺，箭头仅方向；T₀为0°的数学极限，不定义0°退化圆周期。假设理想质量集中轻绳、无空气阻力、绳不伸长，初始速度满足匀速水平圆周状态；非实际悬挂设备、载荷或实验安全设计。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
