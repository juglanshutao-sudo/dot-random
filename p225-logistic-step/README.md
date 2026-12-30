# 增长步长实验
归一化 Logistic 方程 y'=r y(1−y)，精确解 y0/[y0+(1−y0)exp(−rt)]；Euler、显式梯形Heun、经典四阶RK。等T、等步数（每步1/2/4次F调用），不等工作量或耗时。数值不裁切，若出界记录，非有限或|y|>1e100中止；发散仅保留成功步的max，终点误差null。
真实固定实验 y₀=.1,.5,.8 ×r=.5,2,4 ×N=4,8,16,32,64,128,256 ×3方法共189，164完整/17出界/8发散；13888已保留样本。y0=.1,r=2,T=8,N128→256最大误差观察阶 Euler1.00268、Heun1.96223、RK4 3.96160。粗步长反例(.8,4,T8,N8)存在出界/发散，不作“所有步长有效”的承诺。固定采样误差、非严格连续误差；浮点舍入和局部光滑条件会影响观察阶，非证明。
公开需求与核实参照：
- Brown Heun tutorial，Logistic方程解析解和数值示例：https://www.cfm.brown.edu/people/dobrush/am33/Mathematica/ch3/heun.html
- University of Minnesota Duluth numerical ODE Euler/Heun/RK与误差阶：https://www.d.umn.edu/~mhampton/NA/ODEInt/
- Ohio State Ximera RK方法，比较改善Euler与不同步长练习：https://ximera.osu.edu/ode/main/rungeKutta/rungeKutta
node test.cjs；node build.cjs；node experiment.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。原始JSON gzip -dc evidence/experiment.json.gz > experiment.json，未压缩SHA见 evidence/experiment-json.sha256。作者验证非独审。
