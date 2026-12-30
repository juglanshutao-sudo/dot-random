# 分数回折

需求证据：SUNY Albany 的经典代数课程将连分数与辗转相除算法、递推与 Bézout 联系；Drexel 课程要求比较连分数部分商与欧几里得商；LMU 讲义说明收敛分数和有理数的有限表示。本原创工具使用精确整数计算并展示实际轨迹。

已核实参考：
- [SUNY Albany Continued Fractions and Euclidean Algorithm](https://math.albany.edu/math/pers/hammond/course/cfrac/confrac-c.html)
- [Drexel Rational Reconstruction and Continued Fractions](https://www.cs.drexel.edu/~johnsojr/2012-13/fall/cs300/lectures/cf.html)
- [LMU Continued Fractions](https://www.math.lmu.de/~forster/lehre/vorlC4s_cfr.html)

直接打开 index.html。分子、分母为最多60位十进制整数（含符号），分母非0，负分母规范到正；先约分。Euclidean 分解使用数学 floor 而非 BigInt 默认的向零取整；余数非负。p/q 递推与反向嵌套重构交叉核验。每步误差为 n/d−pᵢ/qᵢ 的约分有符号分数。输入连分数1–300项，首项任意整数，其余必须正；末项1可接受，输出规范形式（若超过1项末项大于1）。文本≤5000字符、重建分子分母≤60位；中间计算加121位保护。只支持有限有理数，不声称计算无理数或任意最优近似。

V0先写测试保留缺模块红；V1真实4050有符号分数组合，反向嵌套、误差精确等式及邻项行列式核对，60位边界和非法输入；V2双向交互与旧结果失效；V3双宽真实离线浏览器。
