# 库存找零实验
有限库存变体与 P302 无限币找零明确不同。FSU区分有界/无界，Stanford组合算法资料介绍有限多重集及最小枚数，Stony Brook编程材料给出有限数量变体。此处货币只是数学整数，1–6个不同面额1–100，每种可用0–8枚，目标0–200。贪心从大到小受库存约束；DP按前i种库存枚举第i种可用k，回溯每种用量。独立全库存组合笛卡尔积枚举。贪心部分失败与真正无组合严格区分，空目标0枚。
## 探索
216个合成库存场景，n3/4/6、三种库存分布、种子1–6、目标6/15/28/45；每组72。稀少/混合/较多中真无解60/41/14，贪心失败但可解1/7/11，贪心可解却枚数更多0/0/8。独立枚举全部核验DP。显式库存反例[1:0,2:3,5:1]目标6，贪心取5卡住，最优三枚2；另[1:2,3:2,4:1]目标6贪心3枚、最优2枚。原始逐场景数据及真实计数 evidence/experiment.json 和 experiment-summary.txt。不同单位不衡量实际速度；有限案例不证明canonical，也不声称真实货币系统规则。
## 迭代
V0 独立库存组合核验及见证断言缺模型失败；V1 1248种子库存/金额及反例、无解；V2 库存表及贪心剩余/最优/穷举与计数；V3 真实离线Chromium1440/320、反例、目标/库存极值、无效、清旧状态和截图。node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=实际Chrome python browser_test.py。
## 核实参照
- https://people.sc.fsu.edu/~jburkardt/cpp_src/change_dynamic/change_dynamic.html — 明确有限库存变体。
- https://crypto.stanford.edu/~blynn/haskell/change.html — 有限多重集与最少枚数任务。
- https://www3.cs.stonybrook.edu/~sbps/docs/sbps.pdf — 有限币组合算法练习。
