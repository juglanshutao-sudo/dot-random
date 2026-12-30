# P61 缺页轨道
双击 index.html。1–20 页框、0–999页号、最多500次访问，开始缓存空。FIFO 以加载时刻排队；LRU 命中刷新最近使用序列；OPT 看未来最远请求，无下次使用的位置视为无限，平局按缓存位置。OPT 是离线下界，不能用于实际在线决策。逐步访问显示实际缓存内容、是否命中、谁被换出；容量表重复计算所有1–20容量，无外联。Belady 例 1 2 3 4 1 2 5 1 2 3 4 5，FIFO3框9次、4框10次缺页。

## 真实核实来源
- [OSTEP 页面置换策略，p5](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf#page=5)：FIFO与Belady异常。
- [UW CS537 lecture](https://pages.cs.wisc.edu/~bart/537/lecturenotes/s19.html)：FIFO、LRU、MIN及实际内存有限的需求。
- [OSTEP 实验练习 p18](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf#page=18)：公开教学要求改变容量、生成随机访问与比较策略；不是客户委托。

- [Cornell CS414 课程项目](https://www.cs.cornell.edu/courses/cs414/2001SU/program2_update.htm)：独立第三份参照，公开作业要求实现实际页面替换、改变局部性参数并画缺页对比曲线。

## V0–V3
V0 先写经典反例、独立穷举 OPT 与边界测试，缺实现红灯 evidence/v0-red.txt；V1 三组通过（34种子×3容量独立穷举）；V2 实际逐步轨迹/容量扫描、编辑即清过期结果；V3 144组真实实验、导出原始 JSON、双屏离线测试及截图。

## 实验
假设：局部访问中 LRU 累计缺页少于 FIFO，而顺序扫描或均匀随机未必如此。用 LCG seeds1..12，180次访问，12个页号； uniform 均匀分布；local 每35次切到下一组4个热点，85%命中当前热点生成规则；cycle 固定12页循环、相位由种子决定。4容量3/4/6/9共144组，实际原始记录 evidence/experiment.json。各类型累计 FIFO/LRU/OPT：uniform 4830/4877/3109，local 2577/2405/1680，cycle 8640/8640/5268。局部访问支持假设，循环重复相位和跨容量复用意味着非独立显著性分析；总计并非所有单例或现实工作负载。OPT 全组不劣。未测实际 OS、时延、物理 I/O。

复现：node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py；node -e 'console.log(JSON.stringify(require("./model.js").experiment(),null,2))'。作者自测非独立评审。
