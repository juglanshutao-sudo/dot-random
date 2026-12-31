# 最长公共递增子序列
真实研究需求：LCIS结合LCS和LIS，严格递增且双序列公共，不是P271单序列LIS或P446 LCS。
- https://www.csie.ntu.edu.tw/~kmchao/papers/2005_IPL_LCIS.pdf LCIS定义与DP研究。
- https://www.cs.au.dk/~gerth/papers/jda11.pdf LCIS与非严格LCWIS的区别。
- https://www.sciencedirect.com/science/article/pii/S0304397520301158 对角算法研究与问题定义。
每列0–80项、整数−10000至10000。按A前缀和B末位置DP，扫描时记录较小值的最优长度，在相等时延长；使用不可变前驱保留实际双下标见证，平局保持先找到的状态。
V0独立子集枚举先行、缺模块红；V1 448组长度0–13的A/12项B，枚举A子序列、检测B顺序和递增；核对最佳长度与见证；V2逐行DP和双下标展示；V3实际离线双宽、重复、空、80上界、错误及陈旧状态。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
