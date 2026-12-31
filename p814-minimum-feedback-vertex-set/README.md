# P814 最小反馈顶点集

在小型无向图删除最少节点，让剩余图成为森林。直接双击 index.html，全离线，无依赖。

## 范围及需求
反馈顶点集在无向图上是NP完全问题，明确只做极小图精确枚举。按删除数量从0起枚举掩码，每个候选对保留边并查集检测环；首个可行集就是全局最小。独立真值枚举保留顶点子集并用DFS环检测求最大诱导森林，利用两者互补。多个最优方案选择数值最小删除掩码，未要求全部枚举。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://www.sciencedirect.com/science/article/pii/S0166218X99001808 —— 无向反馈顶点集原始研究及NP完全性
- https://cgi.cse.unsw.edu.au/~sergeg/papers/FVS.pdf —— 精确求解和最大诱导森林等价
- https://networkx.org/documentation/stable/reference/algorithms/tree.html —— 森林无环的定义

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：两个环共用节点0，再连叶子5

作者自验不能代替独立评审。
