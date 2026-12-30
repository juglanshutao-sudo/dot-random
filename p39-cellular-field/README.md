# 生命场标本 P39
本地双击 index.html。三种规则同步更新、24² 环面，逐步、暂停、密度、种子、手工编辑、批量实验及 CSV 导出。
## 可证伪探索
V0 先设普遍假设：HighLife 比 Life 多 B6，因此同初态 60 代后每组存活数不少于 Life。固定参数网格 4 密度 ×16种子×3规则（192次）。V1 实现 LCG（32位）与同步 Moore 邻域，Node 的实际 experiment() 生成 evidence/experiment.json。配对共64组，其中 HighLife>Life 42组，<22组，相等0；种子103、初始概率 .15 为反例，Life 70，HighLife 37。**拒绝这一普遍假设**。Seeds 在 .60 初态的样本中有6次灭绝。不是概率显著性结论：有限网格、代数、规则、种子，密度是伯努利采样概率，并非强制填满定比例；同一组种子重用产生相关样本，不能把192次当独立统计样本。
V2 展示均值/最小最大、灭绝数、反例回放和 CSV。V3 单场可改规则/密度/种子、逐步、触控，打包离线，运行 Node 测试和 Chromium UI 测试。文件证据保留作者测试，不冒充独立评审。
## 核实来源
- [Wolfram MathWorld Game of Life](https://mathworld.wolfram.com/GameofLife.html)：Life 同步状态转换。
- [LifeWiki HighLife](https://conwaylife.com/wiki/HighLife)：B36/S23。
- [LifeWiki Life-like 规则列表](https://conwaylife.com/wiki/List_of_Life-like_cellular_automata)：其它外总和式规则。
- [Turney, Measuring Behavioural Similarity of Cellular Automata](https://direct.mit.edu/artl/article-pdf/27/1/62/1925150/artl_a_00337.pdf)：Moore 8邻域及 B/S 记号；不同规则存在不同行为。本实验为原创独立复现，不宣称复现该论文。
## 复现
python build.py；node --test test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。

V4 / 0.1.1：作者复看发现种子非法时旧场仍可运行，修正为即时重置合法种子、非法时冻结旧场并禁用运行/单步和编辑。浏览器回归新增空输入与显式0种子检查，保留 v0.1.0 测试日志。
