# 曲柄滑块运动尺
同轴滑道，右装配支路，x=r cosθ+√(l²−r²sin²θ)，正θ逆时针，正x向右。恒定ω，精确求θ的一阶二阶导得到 v,a；死点正弦按数学零处理，避免负零。r/l≤0.99边界用规范Number.toString表示的十进制比较100r≤99l，不宣称任意输入字符精度。平方根使用差积避免近奇异消减；r=.001–10m，l=.001–100m，|ω|≤100rad/s。理想刚体几何，不涉及真实设计、载荷或制造。
公开需求：Amrita 课程明确要求画滑块曲柄位移、速度、加速度曲线 https://www.amrita.edu/course/kinematics-machines/
Union College 机构位置方程 https://rbb.union.edu/courses/mer312/content/data/Lectures/MER312%20L07%20Mechanisms%20and%20Position.pdf
Penn State ME481 位置与速度教案 https://www.me.psu.edu/sommer/me481/notes_03_01.pdf
V0红；V1独立解析测试发现−0表示，修复及十进制比值边界补测；V2归一化机构图和PVA；V3实际双宽浏览器。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
