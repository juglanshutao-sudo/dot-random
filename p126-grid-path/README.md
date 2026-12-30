# 地形寻路勘测
打开 index.html，生成2–30边长正方带权图（种子0–2^32−1）。模型另支持矩形、非负整数进入格成本和0成本，null阻塞，起点免费。四邻域无对角；A*启发式全局最小通行成本×曼哈顿，对每条边满足一致性、目标0，若最小成本0则退化为Dijkstra；两者在目标从待选集合取出并确定后停止。用线性扫描找最小优先级，平局按行优先ID。只计已取出扩展节点（含目标），不是墙钟速度。
## 真实实验
20种子×3地形×2规模=120图，原始格值、路径、成本、扩展序列与count保存在 evidence/experiment.json；不可达 cost=null（模型Infinity）。均匀/权重/障碍各40图，A* / D扩展10880/10880、10452/10749、6343/6530；17障碍图均不可达。所有代价一致。均匀有大量平局，行优先造成相同扩展数。额外100小图独立Bellman-Ford oracle及路径相邻/cost校验，手算/零成本/障碍/非法输入。
## 参照
- Stanford EE365 https://web.stanford.edu/class/ee365/lectures/astar.pdf ：一致启发式和二维格。
- Illinois CS440 https://courses.grainger.illinois.edu/cs440/fa2024/lectures/astar.html ：四邻域曼哈顿/一致性。
- Cornell CS312 https://www.cs.cornell.edu/courses/cs312/2007sp/recitations/rec26.html ：A*优先级及Dijkstra导出。
## 迭代
V0测试先写，模型未建立失败；V1真实搜索、Bellman-Ford/实验；V2双网格扩展步进；V3失效/双尺寸真实浏览器。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独评。
