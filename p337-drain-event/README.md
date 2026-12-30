# 排液事件实验台
恒截面水箱的理想准稳态Torricelli排液，ḣ=−k√h，k=(a/A)√(2g)，T=2√h₀/k；h=h₀ max(0,1−t/T)²，排空后恒零。只允许h₀=.01–10m、a/A=.0001–.05、N=5–5000；g=9.81。不是现实设备设计、实验或安全判断。Euler每次一阶显式更新，末段负液位前按起点斜率线性检测零；显式中点法对正液位用两阶段，若末段起点解析剩余时间≤步长直接记录该时刻并截断。高阶与事件算法不同，不是相同导数评估成本；近零导数不光滑，不能承诺整体二阶事件收敛。图画实际事件时间，而误差表是各自保留的网格点（含事件所在步终点，之后数值为零）。
12种h₀及面积比×5种步数×2方法=120真实轨迹；15312网格点，55位Decimal计算解析参照的最大误差2.263e−15m，排空时间差<6.697e−13s。h₀=.01、a/A=.0001、N=5的Euler最大网格误差0.000853m、事件提前26.33%；中点0.000208m、事件迟14.43%；N500分别7.37e−6、1.99e−8m，事件相对误差−0.714%、+0.141%。这些案例的比例缩放相关，不宣称120独立物理系统，更不推广到非恒截面。
需求及来源：Ohio State ODE建模排液活动 https://ximera.osu.edu/ode/main/drainingTank/drainingTank
Toronto 微积分课Torricelli微分方程 https://www.math.toronto.edu/burbulla/lecturenotes187/Chapter8.pdf#page=37
Colorado Math2300可分离方程排液题 https://math.colorado.edu/math2300/projects/projects/2300Project12ToricelliSol.pdf#page=2
原始全量 JSON 无损gzip，解压可用 gzip -dc evidence/experiment.json.gz > experiment.json，然后 sha256sum -c evidence/raw-sha256.txt；生成 node experiment.cjs，独立复算 python oracle.py（标准库）。V0红、V1六项单测、V2真实样本和独立解析复算、V3两宽实际交互。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
