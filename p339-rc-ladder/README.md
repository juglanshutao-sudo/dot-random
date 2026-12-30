# 双阶RC梯形谱
R1、R2串接；每节点分别C1、C2至共同参考电位，理想输入源无源内阻，输出无外接负载。H(s)=1/(1+bs+as²)，b=R1C1+R1C2+R2C2，a=R1R2C1C2。令x=R1C1,y=R2C2,z=R1C2，则判别式=(x−y)²+z(2x+2y+z)，避免近重根相消。较大时间常数(b+sqrtΔ)/2、较小a/τslow；极点−1/τ。幅相由两个因式化的一阶响应计算，不等同于两个未加载级相乘。相位从0趋−180°。DC单独处理，频轴随极点范围展开。纯课堂理想电路，不涉及真实硬件。
公开需求及来源：CMU二级节点方程课程 https://course.ece.cmu.edu/~ee321/spring99/LECT/lect2jan15.pdf#page=22
Iowa State RC梯形极点示例 https://class.ece.iastate.edu/ee435/lectures/EE%20435%20Lect%2013%20Spring%202014.pdf#page=12
SUNY New Paltz二阶无源RC教学 https://www.engr.newpaltz.edu/~zunoubm/S20/electronics2/Lecture_Notes/Filters/L7-Active%20Filters.pdf#page=19
V0红；V1六项模型测试；V2频响图及电路示意；V3实际双宽极端、DC与改值清旧值。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
