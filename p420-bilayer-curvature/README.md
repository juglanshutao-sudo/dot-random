# 双层梁自由热曲率
完全粘结、矩形同宽两层、均匀温差，线弹性平截面。界面y=0，下层负上层正，ε=ε_interface+κy，κ正表示应变沿y增加。无外力矩与轴力，刚度形心ybar=ΣEAyi/ΣEA，弯曲刚度关于形心D=Σ(EI+EA(yi−ybar)²)。利用两层加权协方差κ=(K1K2/(K1+K2))(y2−y1)(α2−α1)ΔT/D避免近系数消减；规范Number十进制计算α差、刚度形心分子与平均应变分子，最终转浮点。σ=E(ε−αΔT)，内力为截面线性应力积分，矩关于界面。形心不是热应力零点；忽略端部、剪切、三维与非线性效应，不可用于实际材料、结构或承载设计。
公开需求及参考：MIT双金属热应力与弯曲课程 https://live.ocw.mit.edu/courses/16-20-structural-mechanics-fall-2002/9116903dab61fcd685f268bd3c97f733_unit9.pdf#page=14
UCSB KITP双层材料热曲率平衡 https://online.kitp.ucsb.edu/online/sheets16/matsumoto/pdf/Matsumoto_Sheets16_KITP.pdf#page=29
NC State双材料条带力矩及自由边界理论研究 https://mae.ncsu.edu/eischen/wp-content/uploads/sites/17/2016/08/GEOMETRIC-NONLINEARITY-IN-A-BIMATERIAL-STRIP.pdf#page=1
V0红、V1解析及近邻差、V2应力图、V3真实双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
