# 倍增后继轨

需求证据：CSES Planets Queries I 明确要求功能图第k步查询；Laaksonen 竞赛手册 §16.3 讲解后继路径与倍增；USACO Guide 讲解功能图尾部和周期。原创教学入口增加任意小图及 BigInt 超长步数、真实轨迹。

核实参考：
- [CSES Planets Queries I](https://cses.fi/problemset/task/1750/)
- [Competitive Programmer's Handbook, §16.3](https://www.cses.fi/book/book.pdf)
- [USACO Guide Functional Graphs](https://usaco.guide/silver/func-graphs)

打开 index.html，后继表1–24项、值为1…n、指定起点、最多60位非负步数。按 BigInt 二进制置1位使用倍增表，为每一位保留真实跳前/后与距离。步数0返回原点。独立沿后继直到首次重复，计算尾长和周期，再以精确取模定位终点，断开分支和自环可用。所有查询的步数保留 BigInt，仅将已知小于节点数的索引转 Number。

V0先写测试红；V1实际1440随机图查询（1…24节点×12种子×5步数），独立路径/周期预言、跳跃总步数、60位上限；V2单文件操作与过期清理；V3真实双宽离线浏览器。
