# 碰撞观测舱
固定32桶，整数键hash=非负余数，线性检查槽（含空槽），拉链检查实际键（空桶0，不含桶定位）；重复不增。满表最多m检查并返回full，仍能查出已有键；拉链可超载，UI限制128键。不删除/扩容，计数不可直接比较墙钟时间或内存。
## 实验
20种子×2分布×3键数8/24/32=120组。原始键、查询和逐次实际探测路径及最终桶保存 evidence/experiment.json，汇总 experiment-summary.txt；满表未中线性20480次（20×32×32），同桶拉链也20480次。100独立种子用Set校验成功失败、重复、负数和满表边界。合成取模负载，不宣称普适理论。
## 参照
- Princeton https://algs4.cs.princeton.edu/34hash/ ：原理与负载。
- UTK https://web.eecs.utk.edu/~bvanderz/teaching/cs140Sp15/Notes/Hashing/ ：聚集和负载。
- Cornell https://courses.cs.cornell.edu/cs2110/2026sp/lectures/lec20/ ：两种冲突策略及成本。
## 迭代
V0先写测试失败；V1真实结构和120组实验；V2桶渲染及操作；V3满表失败、失效状态及真实双尺寸浏览器。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
