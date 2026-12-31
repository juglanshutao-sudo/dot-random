# P766 最小瓶颈路径

不求最小边权总和，而求路径中最大边权最小的路线。直接双击 index.html，全离线，无依赖。

## 范围及需求
有边权的无向图上求最小瓶颈。扫描 Dijkstra 选未确定的最小瓶颈，沿边松弛 max(现值,w)；边权非负，扩展不能降低已有瓶颈，因此已确定值最优。独立阈值法逐个尝试边权阈值，用 DFS 检查连通性。解中记录真实路径，断开时∞，不将瓶颈误当总长度。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://link.springer.com/article/10.1007/s10994-022-06270-0 —— 论文描述 minimax 瓶颈网络需求和Dijkstra变体
- https://leetcode.com/problems/path-with-minimum-effort/ —— 公开最小最大相邻代价题
- https://cp-algorithms.com/graph/dijkstra.html —— Dijkstra 选择最小未确定代价的基本算法

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：0→4的直接边权7，但0→1→4的最大边权4

作者自验不能代替独立评审。
