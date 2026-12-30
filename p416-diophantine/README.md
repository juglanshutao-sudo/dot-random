# 整数解轨道

扩展欧几里得解 ax+by=c，展示参数化通解及精确回代。

BigInt精确计算，输入绝对值小于10^30。gcd为非负；a=b=0时，c=0则全整数对，否则无解。非零情况 gcd|c 才有解；通解步长为(b/g,−a/g)。除法过程使用绝对值输入，末尾还原符号。

公开需求：伊利诺伊竞赛课程与CMU离散数学材料明确讨论整数线性方程及无限通解。

核实参照：
- https://www.math.cmu.edu/~bkell/21110-2010s/extended-euclidean.html
- https://cs.uwaterloo.ca/~cbright/cdm/03-the-euclidean-algorithm-ran.html
- https://courses.grainger.illinois.edu/cs491cap/fa2019/transcripts/euclids-algorithms/

V0 先写 oracle 测试（缺模块失败），V1 实现通过 Node 测试，V2 离线入口构建，V3 实际 Chromium 双宽操作证据。运行 node --test test.cjs 与 node build.cjs。