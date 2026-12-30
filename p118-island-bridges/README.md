# 潮汐桥务局 P118
双击 index.html。四原创 Hashiwokakero 网络谜题，桥沿正交相邻可见岛（中间无岛）、每边0–2座、不相交、目标度数且全岛连通。随机边集构造连通无交叉图，再穷举3态边和所有规则确认唯一。提示检查已有桥可作为下界扩展，可能需要撤销。
## 参照
- [Nikoli Hashiwokakero](https://www.nikoli.co.jp/en/puzzles/hashiwokakero/)：桥数和全岛连通。
- [Hashi.info](https://www.hashi.info/)：不能越岛、交叉。
- [Simon Tatham Bridges manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/bridges.html)：配置、桥数与断开的分量提示。
## 迭代
V0 邻接正交、交叉、连通验证及搜索测试；V1 SVG岛与桥状态；V2 度数、拒绝交叉、撤销、全局提示；V3 实浏览四关全解与撤销、双屏离线。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。

V0.1.1 作者复查：补拆桥模式，避免单桥达到度数后加第二座被规则挡住而无法直接拆除旧桥。减少一座后支持撤销；提示自动切回建桥模式。真实浏览器测试0→1→0和撤销并重跑各关。
