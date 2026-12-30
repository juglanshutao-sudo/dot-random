# 一线闭合
双击 index.html，原创四关3×3 Slitherlink。数字限制围边数，使用的边连接成一个闭环，每顶点度数0或2、无分支或第二环。点击线槽画线/排除/擦除，支持单边提示、撤销和重开。核对时待定边按不使用处理。
## 唯一性
Python 枚举512个格集合，取每格四边异或的内外边界，保留度2且单连通的213个简单环（任意简单整点格环围成一格集合）。固定种子485选6 clue位，按边数签名归组，除去大于3的线索，选唯一且至少8段的四个不同环。JS独立从最小顶点DFS直接枚举无重复环，反向消重，亦为213条；逐题独立验证唯一。
## 核实参考与需求
- [Nikoli official Slitherlink](https://www.nikoli.co.jp/en/puzzles/slitherlink/) 官方规则。
- [UK Puzzle Association guide](https://ukpuzzles.org/ukpl/library/Slitherlink%20Puzzle%20Guide.pdf#page=1) 比赛/学习需求与线索示例。
- [Krazydad Slitherlink](https://krazydad.com/slitherlink/index.php) 实际玩家多难度解谜需求。
## V0–V3
V0 规则和唯一检测先写无模型失败；V1 原始格边界生成；V2 独立213环DFS验证；V3 实际两宽四关逐一解完、单边提示和撤销、重开、≥24px点击区和无溢出。
复验 python generate.py; node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
