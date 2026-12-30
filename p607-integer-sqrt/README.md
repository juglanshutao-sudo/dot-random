# 整数根工坊
Cornell Nuprl形式算法讨论逐二进制对整数开根，Akalin给出整数Newton推导，Oracle BigInteger的接口明确根和余数规范。输入非负十进制1–120位，BigInt全程。二进制逐对恢复算法维护已读前缀平方根s与余数r；下一对d让余数4r+d，试减4s+1，根扩位。Newton初值2^ceil(bits/2)，整数向下取整迭代，当下一值不再下降取当前值，0单独处理。输出两精确根、余数和不等式证书；计数各自算法步骤而非运行时。不同于实数近似求根。
## 迭代
V0 先写独立BigInt二分、根平方/下一个平方及余数断言，缺模型失败；V1 1320个独立小整数及大位数near-square/2幂附近，根和余数均精确；V2 双算法轨迹/证书视图；V3 实际离线1440/320，完全平方、0、120位界、错误、切换矩阵和清旧结果截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://nuprl-web.cs.cornell.edu/MathLibrary/integer_sqrt/ — 整数根定义与每二位递推。
- https://www.akalin.com/computing-isqrt — 整数Newton初值与停机。
- https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/math/BigInteger.html — 根/余数正式API规格。
