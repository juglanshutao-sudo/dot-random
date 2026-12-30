# 二元线性方程台

GF(2)增广矩阵行消元，特解、自由变量、矛盾证书。

GF(2)的加减均为XOR，乘法是AND。变量0–40，方程0–60；空文本为零条方程，每行恰n+1个bit。行号和变量编号0基。解集为特解加自由基的任意XOR；矛盾行证书为原始方程行的XOR得到0=1。仅教育合成矩阵。

公开需求：开源GF2求解器明确提供一致性、秩及自由变量，MIT公开课讲高斯与Gauss-Jordan消元。

核实参照：
- https://people.ac.upc.edu/enricm/Pubs/pdp2015_slides.pdf
- https://nessan.github.io/gf2/md_docs_2pages_2BitGauss.html
- https://github.com/mitmath/1806

V0 先写 oracle 测试（缺模块失败），V1 实现通过 Node 测试，V2 离线入口构建，V3 实际 Chromium 双宽操作证据。运行 node --test test.cjs 与 node build.cjs。