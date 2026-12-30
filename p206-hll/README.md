# 基数估计薄雾
uint32非负键，确定性32位混合哈希(seed xor+avalanche)，高p位桶、剩余首1位置rank，最大值寄存器。p4–12模型，UI4/6/8/10；raw按原始论文alpha，E≤2.5m且V>0线性计数。最大50000流长度、UI10000；不模拟大范围修正、不是Redis实现。精确Set只为评估；寄存器数量并非JS实际内存。相对误差空域无定义，1.04/√m是理想哈希模型渐近标准误差、非误差上限。
## 实验
20种子×3流分布×2长度×3p=360组；原始流及寄存器、raw/校正、精确基数与带符号相对误差 evidence/experiment.json。p4/6/8分别MAE22.40/8.99/4.71%、RMSE26.85/11.32/6.28%、实测最大75.97/41.40/24.42%。100额外流×3p独立字符串位解析oracle对照每个寄存器，空集合与重复不变。
## 参照/需求
- Flajolet等原始HLL论文 https://algo.inria.fr/flajolet/Publications/FlFuGaMe07.pdf ：rank、alpha与小范围linear counting。
- Stanford CS166公开作业 https://web.stanford.edu/class/archive/cs/cs166/cs166.1256/psets/ps3/ ：HLL误差及小基数修正任务。
- Redis HLL docs https://redis.io/docs/latest/data-types/probabilistic/hyperloglogs/ ：实际distinct需求；非格式兼容。
## 迭代
V0测试先写失败；V1真实寄存器及360实验；V2估计表和完整桶；V3空值/参数失效、1440/320真实浏览器。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者自测非独审。
