# 约数双轨
十进制有符号最多256位BigInt，取绝对值，gcd(0,0)=0约定。Euclid模运算；Stein抽共同2因子、右移偶数、减去较小奇数、最后乘回因子。分类计数只计操作数右移、减法、最后恢复乘法；因子左移、比较、交换未计。操作不是等成本、位长不同且不等同时间。
## 实验
24种子×5类型=120对原始输入、两法全部步骤与结果 evidence/experiment.json；Python math.gcd 独立全部核验；200小对直接枚举公因数oracle。各型真实统计见experiment-summary.txt。Fibonacci、2幂、极端不平衡、随机与零均覆盖；极端2作为小除数让Euclid模数很少而Stein多步骤，不宣称普适。
## 参照/需求
- Cornell CS2800 https://www.cs.cornell.edu/courses/cs2800/2016sp/lectures/lec11-gcd.html ：Euclid递推。
- UTSA math https://mathresearch.utsa.edu/wiki/index.php?title=LCM_%26_GCD ：Stein二进制GCD。
- UChicago CMSC37115公开作业 https://people.cs.uchicago.edu/~laci/19mathreasoning/hw.html ：Euclid终止与轮数分析教学需求。
## 迭代
V0先写测试失败；V1真实BigInt算法与固定实验；V2步骤表、分类计数；V3非法/失效、1440/320实际离线操作。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
