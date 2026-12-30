# 跳珠之径
5×5原创四关，单珠逆跳固定种子构造，5/7/9/11珠逐步递增。正交跳过一珠到空洞，消去中珠。位图状态DFS+失败状态缓存找任意成功路径，提示首跳。允许任意终洞；不承诺唯一解。限制最多11珠，搜索规模有限。
- [MathWorld Peg Solitaire](https://mathworld.wolfram.com/PegSolitaire.html)
- [George Bell 原始研究/问题](https://gibell.net/pegsolitaire/)
- [公开在线多形状需求及规则](https://omerkel.github.io/Peg-Solitaire/)
V0红测试；V1逆跳/DFS；V2状态可玩UI与撤销；V3双宽四关完整实跳。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
