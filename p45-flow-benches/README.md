# P45 流线测站
打开 index.html，离线运行。容量为 0–999 整数，2–24 节点，0 为源，n−1 为汇；允许反向边，不许同向重复。两算法分别建立残量网络；每条原始边独立跟踪残量，证书检查每条边 0≤f≤c、每个中间节点流入等于流出、源汇净流量和可达集最小割。本程序为教学/研究，不是物理网络设计工具。

## 需求与参考（2026-12-30 公开原文核实）
- [NetworkX EK](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.flow.edmonds_karp.html)：单商品最大流、残量网络、本法 O(VE²)。
- [NetworkX Dinitz](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.flow.dinitz.html)：分层残量网络，O(V²E)。
- [NetworkX minimum_cut](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.flow.minimum_cut.html)：需求证据，算法库明确提供求最小割/最大流接口；切分值等于流值，支持可核验结果。不是客户承诺。

## V0–V3 实际记录
V0：编写独立穷举最小割测试、反向边、断开、非法边测试；无实现时记录 evidence/v0-red.txt。 V1：实现两个算法与证书，100 个随机小图均与穷举一致；evidence/v1-test.txt。V2：同一模型内嵌 HTML，绘制流量/割边及完整表格，支持编辑/生成/样例；限制密集图的可读性（>70 边以表格替代）。V3：运行 108 组实验并加 JSON 导出，Playwright 桌面窄屏实际操作含无效输入、生成、恢复及导出；evidence/browser-test.txt；实际截图 desktop/mobile。

## 探索
可证伪假设：Dinic 总边检查数更少，但不是每图都少。使用确定性 LCG 生成 8/12/24 节点，p=.15/.35/.65，12 个种子，共108组。原始结果 evidence/experiment.json。全部证书一致，Dinic 少25组、多71组、持平12组；合计 EK 151522、Dinic 109043 次。说明总计支持假设，但典型逐图并非优势；不等于运行时间。BFS 与 DFS 检查成本不同，不含验证证书，随机图分布有限，不可外推全部图类型。

## 复现
node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。node -e 'console.log(JSON.stringify(require("./model.js").experiment(),null,2))' 可重跑统计。作者自测不等于独立评审。

0.1.1：根据独立预审发现的陈旧证书问题，编辑 n 或 edges 立即清空证书、流值、图及增广记录；无效生成也清空结果。回归检查此行为。
