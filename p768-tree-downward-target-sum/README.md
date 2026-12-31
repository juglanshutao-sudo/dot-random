# P768 向下路径目标和

只统计从祖先走向后代的非空路径，利用 DFS 前缀和频次。直接双击 index.html，全离线，无依赖。

## 范围及需求
向下路径可以从任意祖先开始、任意后代结束，不能跨兄弟。DFS 在进入节点时计算根前缀和，先查询 sum−target 在活跃祖先前缀表中的出现次数，再插入当前前缀；退出节点后撤销。初始虚前缀0使根开头路径计数正确，零目标不计空路径。核心每节点一次 Map 更新与查询，期望 O(n)；为浏览证据独立枚举全部端点/祖先，最坏平方路径数量与更多展示开销。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/path-sum-iii/ —— 公开二叉树向下路径计数需求
- https://usaco.guide/silver/prefix-sums —— 利用前缀差计算区间和
- https://github.com/doocs/leetcode/blob/main/solution/0400-0499/0437.Path%20Sum%20III/README_EN.md —— 公开 DFS 前缀频率回退教学例

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：经典示例，目标和8，3条路径

作者自验不能代替独立评审。
