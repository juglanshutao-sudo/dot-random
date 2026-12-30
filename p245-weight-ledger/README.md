# 权重格账簿
Kakurasu规则；四原创4/5/5/6阶固定随机种子，行重量为黑格列位置编号和，列重量为黑格行编号和。全部格黑或白，唯一解由逐行合法子集、同步列子集完整枚举筛题。实时当前/目标，撤销、提示与冲突。未声称特定人力难度。
- [Puzzle Kakurasu 规则](https://www.puzzle-kakurasu.com/kakurasu-rules.html)
- [Canadian Mathematical Society ATOM XVII](https://cms.math.ca/wp-content/uploads/2022/10/ATOM-XVII-Mathematical-Logic-Puzzles-on-a-Grid-1.pdf#page=28) 加权逻辑网格教学
- [Bailey's Puzzles](https://baileyspuzzles.com/how-to-play-kakurasu/) 解法和免费谜题需求
V0先红加权/唯一及0/最大；V1子集回溯；V2可选格、提示、动态行列值；V3双宽实际四关。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。双击离线，无外部素材。
