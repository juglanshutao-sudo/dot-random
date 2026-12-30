# 天际线逻辑局
四原创固定种子4/4/5/5阶Skyscrapers；每行列1…N，四侧可见数限制，空白边缘无限制。随机拉丁方生成线索、逐步删除并枚举行列排列交集唯一性。选中行绘楼视线，未填全仅展示当前数字。撤销、提示、冲突。未声称人工无需搜索。
- [Grandmaster Puzzles](https://www.gmpuzzles.com/blog/skyscrapers-rules-and-info/) 规则、竞赛与唯一性。
- [UK Puzzle Association](https://ukpuzzles.org/ukpl/library/Skyscrapers%20Puzzle%20Guide.pdf#page=1) 教学需求。
- [Simon Tatham Towers](https://www.chiark.greenend.org.uk/~jharvey/puzzles/puzzles.html) 在线谜题和四向规则。
V0先红可见性/唯一/重号；V1排列回溯；V2行视图、撤销/提示；V3真实双宽全关。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。双击离线，无外部素材。
