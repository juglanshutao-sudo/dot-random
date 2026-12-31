# P832 树边权路径 XOR

根前缀异或两次抵消公共边，附 LCA 和真实边路径证据。直接双击 index.html，全离线，无依赖。

## 范围及需求
权重位于边 (parent[v],v)，而非顶点。根前缀 XOR 按父序号直接递推；任意两节点路径值是两根前缀 XOR（公共部分每边出现2次抵消）。查询数值 O(1)，二进制提升 LCA 与显式祖先链用于见证展示，独立DFS重算每条路径验证。JS位运算后 >>>0 保持32位无符号（最高位实际参与），不支持64位输入。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://atcoder.jp/contests/ABC201/tasks/abc201_e —— 公开树边XOR距离定义与问题需求
- https://atcoder.jp/contests/abc201/editorial/1827 —— 官方任意两点根前缀XOR抵消共同祖先
- https://cp-algorithms.com/graph/lca_binary_lifting.html —— 用于路径证据的二进制提升最近共同祖先

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：含高位父边与空路径

作者自验不能代替独立评审。
