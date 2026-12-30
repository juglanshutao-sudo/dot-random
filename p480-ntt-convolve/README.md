# 模域蝶形

需求证据：MIT 18.310 的快速乘法讲义明确讲解素数模域 FFT 与原根条件；Drexel 计算代数课程包括模 p FFT 与多项式乘法；Berkeley 研究说明 NTT 以模运算提供准确的多项式乘法。原创交互工具显示两次正变换、点乘、逆变换各层真实数值及逐项匹配。

核实参考：
- [MIT 18.310 FFT Multiplication](https://math.mit.edu/~djk/18.310/Lecture-Notes/fft_mult.html)
- [Drexel CS300 FFT Based Polynomial and Integer Multiplication](https://www.cs.drexel.edu/~johnsojr/sp03/cs300/lectures/lec10.html)
- [Berkeley Fateman, Exact polynomial multiplication using approximate FFT](https://people.eecs.berkeley.edu/~fateman/papers/shortfft.pdf)

打开 index.html，两个1–128项的系数向量（常数项在前，整数−1000000至1000000）取模65537。p−1=65536=2^16，3 的阶用 3^(p−1)=1 与 3^((p−1)/2)≠1 检查。N=最小2次幂≥线性卷积长度，≤256；w=3^((p−1)/N)，校验精确阶N。位逆序，逐层蝶形，逐点相乘，逆单位根及 N 的逆元，截取线性结果并核查后续补零。最大模乘积65536²=4294967296，小于 Number 精确整数界；无浮点近似或符号位溢出运算。结果为模域精确值，不冒称无模大整数乘积。蝶形次数不当作真实运行时间。

V0先写测试红；V1实际300随机卷积与独立BigInt朴素卷积核查，1到256的每个2次幂与独立直接DFT、逆变换、单位根阶测试；V2单文件真实交互各阶段；V3双宽实际离线浏览器。

实际V1修订：直接 DFT 独立核验在N=4发现原实现错误使用 w*=w（初值1因此一直为1）；修正为 w*=wlen 的逐蝶形因子递推，并完整重跑独立DFT、逆变换及卷积测试。真实初次失败记录保留于 evidence/v1-twiddle-fail.txt。
