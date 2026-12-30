# 矩形浮体初稳性
矩形直立浮体给定L,B,H及0<T<H，重心位于中心线KG∈[0,H]。排液LBT、隐含质量ρLBT；浮心KB=T/2，横向水线二阶矩LB³/12，BM=B²/(12T)，GM=KB+BM−KG；纵向以L替换B。GM分子6T²+B²−12T·KG用规范Number十进制精确计算，避免临界正负错判。横向GM正仅为无限小横倾的一阶恢复，负一阶不稳定，零一阶中性。非大角度稳定、抗倾覆或真正船舶安全判断。左剖面与右标高采用各自比例。
公开需求及参考：Carleton课堂交互浮体稳定教学活动 https://serc.carleton.edu/teaching_computation/workshop_2026/activities/313213.html
US Naval Academy水线二阶矩课程 https://www.usna.edu/NAOE/_files/documents/Courses/EN400/EN400_Course_Notes%2C_Summer_2020.pdf#page=80
Cornell Physics of Sailing稳心推导 https://prod.classe.cornell.edu/sites/default/files/2024-11/PHY1205_PhysicsOfSailing_lowres.pdf#page=79
V0红、V1模型与精确GM分类、V2图示、V3真实双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
