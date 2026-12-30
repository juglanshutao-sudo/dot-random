# P46 布隆概率窗
本地打开 index.html。m 32–16384，k 1–16，n 0–4000，查询 1–20000，种子无符号32位；实际用 Uint8Array 每位占一字节，理论空间按 packed bits 计算。固定 in/seed/i 与 out/seed/i 保证样本集合不交叠；非密码散列，无真实身份/安全场景承诺。辅助 Set 只用于教学验证真实性、不属于结构。插入不支持删除，重复插入不增计数。

## 参考与公开需求
2026-12-30 原文核实：[Redis Bloom filter](https://redis.io/docs/latest/develop/data-types/probabilistic/bloom-filter/)：以低内存进行概率式成员检查；[BF.RESERVE](https://redis.io/docs/latest/commands/BF.RESERVE/)：工程 API 明确需要容量与误报率选型；[Redis probabilistic data structures](https://redis.io/docs/latest/develop/data-types/probabilistic/)：减少昂贵的磁盘/网络查询是实际需求，不是客户委托。本实验非 Redis 的实现，散列及统计方法不同。

## V0–V3
V0 先写测试记录缺实现失败（evidence/v0-red.txt）；V1 实现 filter、真实成员对照、理论公式、确定性实验（3/3，evidence/v1-test.txt）；V2 实际位图与单项查询/插入、无效输入清除陈旧结果、真实位数和教学内存区别；V3 固定实验分组条形图、原始记录导出、桌面与窄屏入口回归（browser_test.py）。

## 96 组实验
可证伪假设：增大 k 不一定更好；较高 m/n 下最佳采样 k 通常更大（本实验网格有限）。3 种 m/n × 4 种 k × 8 个种子；每组插入160，负查询3000（总 288000）。保存 evidence/experiment.json。实测 m/n=4 时 k=1/3/5/7 误报率分别约22.39/14.74/18.56/28.21%；m/n=8 时 12.06/3.10/2.14/2.45%；m/n=12 时7.74/1.04/0.43/0.34%。此网格支持假设，k=7 在 m/n=4 下比近似26.28%更高，不能仅用公式作保证。全部漏报为0，因只加不删、不更改参数。结论仅限固定散列和字符串，不能推断所有分布，未测时间/内存真实开销，哈希非密码学。

## 复现
node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。node -e 'console.log(JSON.stringify(require("./model.js").experiment(),null,2))' 可重跑原始数据。作者测试非独立评审。
