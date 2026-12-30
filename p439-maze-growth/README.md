# 迷途生长实验
双击 index.html 离线运行。设定 2–24 边长整数及 0–4294967295 整数种子；点击生成，双图展示、直径高亮和度数统计。参数一旦改动即清除过期图。固定 24 对实验 CSV 下载不随当前参数改变。

## 研究与结果
假设 DFS 具有较少死端、更长直径；同一尺寸和种子对照（8、12、16 边长，各种子 1,7,11,31,101,419,1234,4294967295）。两算法均从格 0 开始，LCG 1664525/1013904223；DFS 从栈顶格均匀选未访问邻居；随机边 Prim 从边界候选边均匀取一条，已访问终点的候选边舍弃。两法都每次只连接到未访问格，因而连通 N−1 边、无环。随机边变体不等于随机顶点变体或加权 MST；同一 seed 不使消耗序列等同。树上双 BFS 找直径路径；独立 Python 全点 BFS 核验全部 48 树。样本内 DFS 死端 24/24 少于 Prim（均值 16.958/48.542）；直径 24/24 长于 Prim（95.75/38.667）；3、4 度路口各 24/24 少。仅有限本实验；不对其他随机分布、主观难度或实际性能推广。原始边集与统计见 evidence/raw.json。

## 核实参考及需求
- [Jamis Buck: Recursive Backtracking](https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking.html) 实现及无环原理。
- [Jamis Buck: Algorithm Recap](https://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap.html) 明确随机边变体和算法形态比较。
- [Al Sweigart: The Recursive Book of Recursion, Chapter 11 Maze Generator](https://inventwithpython.com/recursion/chapter11.html) 教学应用与长走廊特征，公共编程学习需求。
- [University of Illinois maze generation project](https://new.math.uiuc.edu/math198/MA198-2015/rbkaufm2/docs/files/ProposalD1.pdf) 课程项目比较不同生成法。

## V0–V3
V0：先写树、不合法参数与两格直径测试，无 core 时红灯（原日志）。V1：模型、BFS、固定种子测试。V2：48 实际原始边表、独立 Python 全点 BFS、统计。V3：SVG 直径图、过期清除及双宽离线参数/CSV操作验证。
复验：node --test test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
