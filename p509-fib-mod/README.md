# 斐波那契三径

需求证据：UT Austin 算法讲义讲解 Fibonacci 矩阵幂与重复平方；Surrey Fibonacci 公式清单含倍增恒等式；Illinois CS/ECE374 以线性递推说明动态规划与整数计算代价。原创系统对相同模数和序号执行三种方法，实数值与操作计数对照。

核实参考：
- [UT Austin Fibonacci lecture notes](https://www.cs.utexas.edu/~ecprice/courses/331/sp24/notes/fibonacci.pdf)
- [University of Surrey Fibonacci and Phi Formulae](https://fibonacci-numbers.surrey.ac.uk/Fibonacci/fibformulae.html)
- [Illinois CS/ECE 374 Dynamic Programming](https://courses.grainger.illinois.edu/cs374al1/fa2026/lectures/dynamic-programming.html)

打开 index.html。n=0–100000，模数正整数最多60位，BigInt全部精确。倍增按二进制最高位到最低位，F(2k)=F(k)(2F(k+1)−F(k))，F(2k+1)=F(k)^2+F(k+1)^2。矩阵用普通2×2乘法，对每位先平方再条件乘Q（没有对称剪枝）；线性递推确实执行n次。三者返回F(n)和F(n+1)并核实同值。模加减、模乘分别计数，计入代码实际调用；初值约简、循环、复制与比较不计。计数不代表时间，不宣称一种算法的实际速度优势。

45实验：n=0,1,2,7,31,255,1000,10000,100000 × m=1,2,97,1000000007,10^59+7；全结果一致。举 m=97 的实际计数（加减,乘）：
|n|倍增|矩阵|线性|
|---:|---:|---:|---:|
|0|0,0|0,0|0,0|
|31|20,15|40,80|31,0|
|1000|36,30|64,128|1000,0|
|100000|57,51|92,184|100000,0|

node experiment.cjs 重现 evidence/experiment.json 的完整三算法结果、计数与真实轨迹。V0先行测试红；V1真实1506组不取模精确F数列独立验证后取模、计数公式、10万步和60位边界；V2单HTML交互；V3双宽真实离线浏览器。
