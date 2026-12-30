# 递推拾阶

需求证据：ENS Lyon 的计算代数讲义用有限前缀重构常系数递推；格罗宁根大学的研究工作讨论最短线性递推及精确有限行为建模。原创教学工具展示差量、最短阶数和条件续写，不涉及秘密恢复或真实外部设备。

核实参考：
- [Bruno Salvy, ENS Lyon, Polynomial and computer algebra, §4.3.2](https://perso.ens-lyon.fr/bruno.salvy/data/poly-CA.pdf)：有限前缀的常系数线性递推。
- [University of Groningen, On constructing a shortest linear recurrence relation](https://research.rug.nl/en/publications/on-constructing-a-shortest-linear-recurrence-relation/)：有限序列最短关系。
- [Elwyn Berlekamp, UC Berkeley, Algorithms](https://math.berkeley.edu/~berlek/research_interests/algorithms.html)：算法历史。

打开 index.html，选择 GF(p)，p ∈ {2,3,5,7,11,17,101}，输入至多64个域中整数（空串亦允许）。返回最短阶数L、C[0]=1 的系数、实际递推（负系数取模）、每轮差量和阶数轨迹。允许从指定模型条件续写0–32项，非对真实后续数据的推断保证。长度小于完整模型时递推可能不唯一；例如 [0,0,1] 最小阶数3且前缀内无可检验递推方程。L的定义保留初始项条件，尾零不能简单消除。空串及全零序列的最小阶数0。

V0测试先行红，V1 实现 BM 与独立逐阶高斯可行性检查，真实穷举 p2/p3 的长度0–7全部序列，核对阶数/递推残差，另外30组生成案例；V2 单HTML界面及条件续写/失效清除，V3双宽真实离线浏览器。
