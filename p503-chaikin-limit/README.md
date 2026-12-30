# 切角收敛曲册
双击 index.html，选择8条闭合原创控制多边形、切角0–6轮。Chaikin 每条边生成1/4与3/4点，闭合周期处理；极限解析式每段 B_i(t)=1/2(1−t)^2P_{i−1}+(1/2+t−t²)P_i+1/2t²P_{i+1}。控制点为单位方形内相同坐标。曲线与折线均可见；面积为绝对代数面积，样条Green积分每段用Simpson（低次多项式精确积分）。距离代理为双方顶点到对方折线的最大最近点距离较大值，极限曲线每段32样本，不是精确Hausdorff，细分后代理还受参考离散影响。
## 实测
8条（正方形、三角、六边形、凹箭头、凹星、三组种子503径向多边形）×7状态。独立 Python 用三控制点二次 Bezier 转换、三点 Gauss–Legendre积分及NumPy向量最近线段复核56状态。0/2/4/6轮平均绝对面积误差 0.03550648/0.00221916/0.00013870/0.00000867，平均距离代理0.102609/0.0061228/0.00040099/0.00010022。仅这8条和有限采样；参考采样有限会影响细尺度距离，不声称通用误差速率或任意输入性能。
## 核实参考与真实需求
- [UBC Chaikin's Algorithm of Curves](https://people.ece.ubc.ca/saifz/eece478/course/chaikin.pdf#page=1) 切角公式与计算机图形平滑需求。
- [UW-Madison CS559 Spline notes](https://pages.cs.wisc.edu/~yw/CS559F26W5.html) 切角极限是均匀二次 B 样条。
- [Conti & Dyn subdivision research](https://www.math.tau.ac.il/~niradyn/papers/troms_article_revised.pdf#page=2) 细分曲线收敛与控制点。
- [Farin Curves and Surfaces](https://www.cin.ufpe.br/~mdlm/files/Farin-5a_edicao.pdf#page=151) 闭合二次B样条及细分。
## V0–V3
V0 先写单位正方形面积5/6、端点连续和收敛测试，模块未实现红灯；V1 切角、解析二次样条与指标；V2 实际56状态、独立Bezier+Gauss+向量距离复核；V3 双宽真实8形状切换0/6轮、SVG边界、CSV字节和无溢出。复验 node --test test.cjs; node generate.cjs; OPENBLAS_NUM_THREADS=1 python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
