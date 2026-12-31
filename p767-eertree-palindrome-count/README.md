# P767 回文树 Eertree

每个不同的回文子串建一个节点，统计全部出现次数。直接双击 index.html，全离线，无依赖。

## 范围及需求
维护 -1 虚根与 0 空根，追加每码点时沿回文后缀链接找到可扩展节点；每种实际回文至多新增一次节点。最长后缀计数记录后，再按节点创建顺序逆向传播给较短回文后缀，实现全部出现次数。回文节点和边数量 O(n)；完整字符串证据及枚举校验/UI可能额外占用二次空间和更多时间，不把整个页面宣称线性。显示文本作 HTML 转义。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://arxiv.org/abs/1506.04862 —— Eertree 原始论文
- https://www.sciencedirect.com/science/article/pii/S0195669817301294 —— 同行评审论文及回文计数
- https://www.sciencedirect.com/science/article/pii/S0020019021000892 —— 滑窗回文树后续实际研究

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：abacaba：7个不同回文，12次出现

作者自验不能代替独立评审。
