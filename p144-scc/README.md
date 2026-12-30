# 有向回路群岛
有向图节点0..n−1（模型1–32、UI1–16），边逗号分隔u>v，自环允许、重复拒绝、空边集允许。Tarjan index/low及栈实际事件，Kosaraju正DFS完成序列后反图逆序DFS，双方分量排序规范化以比较集合，不等于发现顺序。最终图颜色表示实际分量（超过8分量颜色循环，文本分量始终唯一）；事件区为真实算法产生的轨迹。
## 验证
手算双向循环、单向跨组、孤点、自环；150固定小图独立 Floyd 双向可达oracle，逐对检查两算法分区、顶点覆盖；非法图、边格式。3组Node及实际双宽浏览器，空边、无效边、切换算法和逐事件。
## 参照/需求
- Cornell CS2112 https://www.cs.cornell.edu/courses/cs2112/2015fa/lectures/lec_traversals/ ：SCC及两种DFS。
- GWU algorithms公开练习 https://www2.seas.gwu.edu/~simhaweb/cs151/lectures/module7/module7.html ：SCC互相可达练习及算法。
- CMU 15-295 https://contest.cs.cmu.edu/295/s26/ ：强连通分量教学题目和Tarjan/Kosaraju。
## 迭代
V0测试先写失败；V1真实图模型和双向可达验证；V2实际分量图及DFS事件；V3输入失效/双宽离线实操。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
