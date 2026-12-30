# P145 微分舍入实验
双击 index.html 离线。真实复数计算对照前向/中心有限差分和解析导数。
## 三个核实来源和需求
- [Squire & Trapp: Using Complex Variables to Estimate Derivatives of Real Functions](https://researchrepository.wvu.edu/faculty_publications/426/)：原始复变量微分法、减少相消误差。
- [University of Michigan MDO Lab: A Guide to the Complex-Step Derivative Approximation](https://mdolab.engin.umich.edu/wiki/guide-complex-step-derivative-approximation)：实际工程导数需求、误差曲线与实现要求。
- [UMN Duluth Introduction to Numerical Methods: Numerical Differentiation](https://www.d.umn.edu/~mhampton/NA/ODEInt/)：公开课程讲解前向/中心差分、浮点损失及截断阶数。
## 方法和限制
前向差分 (f(x+h)−f(x))/h（一阶截断），中心差分 (f(x+h)−f(x−h))/(2h)（二阶），复步 Im f(x+ih)/h（二阶，避免实数近差消减）。实际复正弦 sin(a+ib)=sin(a)cosh(b)+i cos(a)sinh(b)，指数 exp(a+ib)=exp(a)[cos(b)+i sin(b)]，多项式 z³−2z+1 通过复数加法乘法实现，绝非由解析导数反推虚部。参照用 cos(x), exp(x), 3x²−2 的双精度值。范围 x∈[-3,3]，h=10^-1 ...10^-30。误差为绝对误差，适用导数为0；零误差表示与有限精度参照一致而非数学精确，仅绘图中映射到−32。复步要求实轴取实值、实点邻域全纯及计算路径保留虚部；abs、共轭、截断分支/虚部丢失等不直接适用，工具拒绝未知函数。复步也会有舍入或极小虚部下溢、特殊数值算法误差，未做任意精度或无限小步长推断。
## 固定实测
node experiment.cjs：sin、exp、多项式×x −1.2/.3/1.7×h 1e−1至1e−30，共270组（每组3方法），完整数值 evidence/experiment.csv。9个点的前向最佳均h=1e−8，中心最佳h=1e−5或1e−6；复步首个最佳在1e−8至1e−12、均与双精度参照一致。例 exp(1.7) 前向最小误差3.694e−8、中心1.269e−10、复步0（h1e−8）。sin(1.7)中心可达约4.297e−13。这不是普遍最优h；h大时复步也有截断误差；当x+h=x，前向差分退化到0，中心也可能出现不对称舍入，不能从步长缩小就推断更高精度。只在这三解析函数和有限双精度环境实际测量。
## V0–V3实际执行
V0 先写六条测试后实现复函数及误差。V1 真实复值细节、步长控制和三条曲线。V2 固定270组实验和当前30行CSV。V3 拒绝非解析函数及空值、真实离线Chromium步长退化、三函数、CSV、390px。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。证据 evidence，待独立复核。
