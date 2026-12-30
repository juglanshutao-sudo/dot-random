# 共伸长热应力
理想一维线弹性、初始无应力、共同初始长度和均匀温度变化。双材料完全粘结、同心/对称无弯曲，轴向外力零，故共同应变ε=ΣEAαΔT/ΣEA，σᵢ=Eᵢ(ε−αᵢΔT)。直接使用α差乘ΔT和刚度权重求应力，避免两个近似共同自由应变相减。总力残差以浮点数报告。忽略泊松效应、三维界面、屈服、时间效应；非对称双层片自由弯曲不适用。纯课堂模型。
公开需求与参考：Amrita材料力学温升复合杆示例 https://webfiles.amrita.edu/2025/02/mechanic-solid-notes.pdf#page=91
BIET材料力学课程第35页相容条件与轴向平衡 https://www.bietdvg.edu/media/department/ME/data/learning-materials/21ME44.pdf#page=35
Open University工程温度章节载荷平衡 https://www.open.edu/openlearn/science-maths-technology/engineering-technology/engineering-the-challenge-temperature/content-section-2.2/?printable=1
V0失败；V1共同应变及符号测试；V2自由长度与实际对照及平衡表；V3真实双宽验证。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。

v0.1.1 独评发现规范十进制系数 .1/.10000000000000002 的二进制差产生31%相对误差。改为BigInt十进制整数和指数精确构造热膨胀差、加权和及共同应变分子，再转浮点求比值。输入先按Number解析，以其toString规范十进制表示为模型语义，不宣称任意字符精度。相邻系数σ₁=1e−16MPa，正负精确抵消共同应变=0。旧失败证据 evidence/v011-red.txt，新增回归及双宽实际复验。
