# P48 负重价值实验台
双击 index.html。输入每行重量（1–1000）与价值（0–10000），最多60项、整数容量 0–1000。DP 用二维状态 d[i][j]=max(d[i−1][j],d[i−1][j−w_i]+v_i)，不可取项只继承，回溯取严格增益的物品；密度贪心按 v/w 降序取可行完整物品，平分按原序。示例容量50，物品 (10,60),(20,100),(30,120)；贪心160，精确220。0/1 不是分数背包。表显示两法实际选项和重量，图来自最终 DP 行。

## 需求与参考（公开原文 2026-12-30 核实）
- [Google OR-Tools knapsack](https://developers.google.com/optimization/pack/knapsack)：工程库提供在重量限制下最大化价值的求解器，说明实际需求；本作不使用其分支界定算法，也非真实物流规划。
- [MIT 6.006 2020 Recitation 18](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/e88f4499b351ab82ebf07c4de2859272_MIT6_006S20_r18.pdf)：0/1 状态递推及贪心失败。
- [Princeton Knapsack Java](https://introcs.cs.princeton.edu/java/23recursion/Knapsack.java.html)：O(nC) 时间空间和 DP 回溯。仅借鉴概念，代码独立实现。

## V0–V3
V0 先写反例、100随机小例穷举、回溯重量/价值一致性、零容量、非法输入测试，无实现故红（evidence/v0-red.txt）。V1 完成并通过3组单测 evidence/v1-test.txt；精确 DP 与独立枚举一致。V2 内嵌可交互 UI、容量扫描阶梯图、物品实际纳入状态、陈旧输入清除。V3 固定种子实验统计和 JSON 下载、桌面/窄屏浏览实操作与截图。

## 实验
可证伪假设：密度贪心在多数合成实例取得较高比例，但非全局最优。8/16/32 个独立均匀整数物品、各20个固定种子，与总重 20% / 50% / 75%（取整）组合，共180组。原始数据 evidence/experiment.json，180/180可行性及精确不低于贪心检查通过；70组存在价值缺口，平均比例98.82%，最差85.86%。此网格支持假设但不能外推真实分布；种子跨条件复用，非独立统计显著性。DP O(nC) 时间空间（伪多项式），贪心 O(n log n) + O(n) 扫描；未测时延。零最优时价值比例定义1（两者取零），非商业决策优化。

## 复现
node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py；node -e 'console.log(JSON.stringify(require("./model.js").experiment(),null,2))' 重跑原始数据。作者测试非独立评审。
