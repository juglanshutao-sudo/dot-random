# 矩阵富集窗

需求证据：VerifyThis 2017 挑战讨论二维最大子区间的压缩加 Kadane；ECE374 实验用列边界聚合；Bentley 的矩形最大子数组问题衍生研究记录其经典复杂度。原创工具同时给出实际见证、局部压缩搜索以及独立穷举。

核实参考：
- [ETH Zürich VerifyThis 2017 Challenge 2](https://ethz.ch/content/dam/ethz/special-interest/infk/chair-program-method/pm/documents/Verify%20This/challenge2.pdf)
- [ECE 374 Lab 13 Dynamic Programming II](https://ecealgo.com/materials/labs/lab13-sol.pdf)
- [Algorithms for the Maximum Subarray Problem Based on Matrix Multiplication](https://www.jstage.jst.go.jp/article/iis/6/2/6_2_99/_article)

打开 index.html，输入1–20行列、等长每行、整数−10000至10000。按较少维度两边界（行/列）逐次累加，非空 Kadane。当旧和为0继续扩展以保留较早起点。全局相同和选择 (top,left,bottom,right) 字典序最早；显示坐标1起，模型0起。独立二维前缀和枚举所有矩形（按该字典序遍历）检查相同见证，不允许空矩形，全负仍负。主方法复杂度 O(min(R,C)^2 max(R,C))，核对则 O(R²C²)，本工具实际运行两者。

V0缺模块红；V1实际490组小矩阵由直接逐单元求和枚举独立核对，全部负数、零、平局、长短方向、20×20边界；V2单HTML真实交互、可查看压缩数组和局部见证；V3双宽实际离线浏览器。
