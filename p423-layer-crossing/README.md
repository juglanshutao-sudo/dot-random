# 交叉线秩序实验
离线打开 index.html，18个固定种子图，均匀/稀疏/偏置三组各6个。左层0–5不变；右层按原始编号、邻居均值/中位、720个排列最小值，显示真实交叉数。同边或共享端点不计、独立边只有左、右次序相反计一次。孤立点排序到末尾、平局按编号。偏置图 a<2 或 b>3 时 p=.65 否则 .17；均匀p=.42、稀疏p=.2。固定LCG，以相同seed生成各组概率阈值的边。假设：两启发式在此集减少平均交叉数，但非总为最优。局限：仅一侧排序、6+6节点、无权简单图，未测时间，更不推断大图或真实分布。 
## 核实参考及公共需求
- [Tübingen 图绘制论文](https://publikationen.uni-tuebingen.de/xmlui/bitstream/handle/10900/49366/pdf/diss.pdf?isAllowed=y&sequence=1#page=42) 描述两层固定侧及均值中位排序。
- [ASP Competition 2013 CrossingMinimization](https://www.mat.unical.it/aspcomp2013/FinalProblemDescriptions/CrossingMinimization) 实际挑战，图可读性及已知最优实例需求。
- [Monash, Edge crossings in drawings of bipartite graphs](https://research.monash.edu/en/publications/edge-crossings-in-drawings-of-bipartite-graphs/) 真实中位数启发式研究。
## V0–V3
V0 先写交叉、共享点、全排列测试无模型红灯；V1 实现同图三种排序与穷举；V2 18组实际原始数据及Python按左节点组合独立验证12,960排列；V3 浏览器18次配置四图、CSV、双宽实际验证。复验 node --test test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。

## 实际结果
- bary：较原序降低/持平/增加 16/1/1，平均交叉 15.889，3例非最优。反例 sparse/65：6 > 最优5。
- median：较原序降低/持平/增加 16/2/0，平均交叉 16.056，6例非最优。反例 uniform/13：34 > 最优33。
- 原序均值 26.389；最优均值 15.722。仅对实际有限图集。
