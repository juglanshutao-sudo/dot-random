# 稀疏多项式乘法
Rochester和UT Austin课程作业、Waterloo自适应稀疏/密集研究说明零系数密集存储与非零指数记录的实际差异。本工具一元整系数环，输入每式0–40行，指数0–256、系数30位以内有符号整数；先合并重复指数并去零。BigInt保持精确。稀疏Map枚举非零项对乘加并去零；密集朴素卷积枚举所有系数槽对，含零乘法。记录实际乘加对和输入/输出槽数，非时间/位复杂度/真实字节比较。稀疏项对上限m*n，密集为(degA+1)(degB+1)，两者在稠密时接近；不声称比任何优化实现快。区别Karatsuba和FFT/NTT。
## 迭代
V0 独立逐目标指数对角和、多点BigInt求值恒等式及证书断言，缺模型失败；V1 252种子对及零抵消、30位系数乘积/256指数；V2 可编辑双输入、精确输出、表示与项对统计；V3 实际离线1440/320，稀疏高阶、同指数抵消、零和超界、大系数及清旧证据。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://www.cs.rochester.edu/u/pawlicki/CSC172SP01/CSC172/Project%201.htm — 稀疏多项式ADT作业及零槽成本。
- https://www.cs.utexas.edu/~mitra/csFall2022/cs313/assgn/assgn16.html — 正负整数项乘积及去零课程要求。
- https://uwspace.uwaterloo.ca/items/ea0f994d-4396-40f7-b3ec-a80859abd15a — 稀疏与密集表示、适应性研究（本实现为朴素精确法）。
