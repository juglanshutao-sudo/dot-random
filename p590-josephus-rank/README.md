# 环序取签
Josephus循环编号问题是队列/顺序统计训练：Princeton和UT Austin作业要求完整顺序，CSES II要求高效输出全顺序（其跳过k的定义比这里第k个多1）。本工具仅抽象编号标签取签，n1–150，k为1–30位正整数BigInt，从编号1开始计1，取第k个，接着从下一标签计1。Fenwick树将活跃标签计为1、取出清零，通过二进制提升选择存活排名。每轮用(k−1) mod 存量计算前移，树搜索更新O(log n)。列表队列按余数旋转独立模拟，另核验末标签递推。无实际伤害、随机或下注。
## 迭代
V0 先写独立旋转队列及末项递推核验，缺模型真实失败；V1 600组合 n1–100、六种步长含30位大数及完整排列检查；V2 取签逐步视图与每轮真实树探测更新数；V3 实际离线1440/320，已知7/3序列、k1、150大数、无效及清旧，截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://algs4.cs.princeton.edu/13stacks/ — 课程练习输出完整Josephus顺序。
- https://www.cs.utexas.edu/~mitra/csSpring2021/cs313/assgn/assgn15.html — 循环列表与第k个约定。
- https://www.cses.fi/problemset/task/2163/ — 大规模顺序统计挑战，注意skip k与count k相差1。
