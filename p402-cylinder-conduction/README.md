# 三层圆筒热流
理想三同心层、内外壁给定温、稳态仅径向、完全接触、无源和轴向端部影响。第i层热阻R=ln(rout/rin)/(2πLk)，采用log1p(d/rin)稳定薄层；热流率Q=ΔT/ΣR，ΔT以规范Number十进制差计算再转浮点。层间温度由累计R权重决定，单层温度对数变化，单层温降独立列出避免极小温差被输出舍入吞掉。正Q向外，反向负，温度摄氏但温差单位K。截面等比例，薄层可能小于像素尺度；温度图用累计厚度轴。纯教学，不用作绝热/温度设施实际设计或认证。
公开需求：Rice CENG402多层圆筒导热示例 https://www.owlnet.rice.edu/~ceng402/ed1projects/proj99/dsmith/
Georgia Tech复合圆筒热阻课程 https://minds.gatech.edu/Teaching/ME_6300/Class%20lectures.pdf#page=29
UCSB ChE120B复合圆筒稳态热流 https://sites.chemengr.ucsb.edu/~ceweb/courses/che120b/pdf/sec1-1.pdf#page=30
V0红、V1模型与薄层测试、V2剖面/温度、V3双宽实测。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。

v0.1.1：独评发现合法亚正规温差Ti=5e−324/To=0，在高热阻时真实非零Q小于浮点最小量，早期界面误判等温。按精确边界温差判方向，并单独标明热流幅值下溢（不宣称真实为零），温度曲线改用累计热阻归一比例以避免接近等温时坐标数值抵消。新增正反向原反例及实际双宽回归；旧红存 evidence/v011-red.txt。
