# 流路费用账

需求证据：MIT 6.854、UC Davis ECS222B、University of Twente 离散优化课程均讨论最小费用流与逐趟最短路增广。原创小网络工具强调反向残量边的真实撤回，而不是只挑原图便宜路径。

核实参考：
- [MIT 6.854 Min Cost Flow notes](https://courses.csail.mit.edu/6.854/21/Notes/n10-mincostflow.html)
- [UC Davis ECS222B Min-Cost Flow](https://www.cs.ucdavis.edu/~martel/222b/min-cost-flow.pdf)
- [University of Twente Discrete Optimization Lecture 5](https://marcuetz.personalweb.utwente.nl/do/DO_Lecture5.pdf)

打开 index.html。节点2–8，源1汇n，原边必须 u<v，容量0–9，费用0–30，每条边唯一，不要求网络连通。目标流0–20。Bellman–Ford 求残量网络最短费用，允许真实负费用反边；搜索满足距离等式的紧边，恢复无环最短路，然后按瓶颈增广。原始非负费用且零流最优，从已最优的流量逐步增广得该流量最小费用。无增广路时返回最大可行流及其最小费用。独立核查原边容量、守恒、实际费用。目标不可满足明确标出。默认案例必须使用负残量边 4→2（−1），共2流最小费6。仅离线数学小模型，不用于现实设备、支付、分配决策。

V0测试先行红；V1实际800组小流目标与独立穷举每条边0…容量的可行整数流、最大流及最小费用，另外负反边重分配；V2单文件交互与过期状态清除；V3双宽离线浏览器实测。

实际修订：V1独立穷举测试最初错误地将零流记为 JS 负零（-0），严格断言区分 +0/-0 而报错；保留失败日志，改为数学规范化零值，重新通过所有检查。算法与已实测 HTML 未改变。
