# 镜语切分台
Berkeley的CS170考题与Stony Brook、South Carolina算法训练明确提出最少回文分割问题。此工具使用区间回文真值矩阵与前缀最少段动态规划，重建任意最优切法。最多80码点、空串0切0段；Unicode按码点，不按视觉字素，严格匹配不做归一化。不用于自然语言语义分句。O(n²)递推；同分选较小末段起点。
## 迭代
V0 先写独立所有切点mask穷举断言，缺模型失败留档；V1 585组n0–12随机串、Unicode与空串，检查最优切数和见证；V2 加入二维回文矩阵、前缀状态表、真实分段；V3 实际离线Chrome1440/320、无效上界、输入清旧结果、空串及截图。node test.cjs，node build.cjs，CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://hkn.eecs.berkeley.edu/examfiles/cs170_fa04_mt2_sol.pdf — 动态规划考试需求。
- https://www3.cs.stonybrook.edu/~skiena/549/hw/key1.pdf — 最少片段数及回文前缀递推。
- https://cse.sc.edu/~fenner/qexam/qexam-fall-2018.pdf — 最少切点与平方时间课程题。
