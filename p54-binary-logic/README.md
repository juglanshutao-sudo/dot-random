# 零壹棋局 P54
离线打开 index.html。Takuzu 三规则：每行列两数平衡、禁止连续三个相同、行/列分别不重复。四关由固定种子生成并验证唯一，行列红框检查局部规则，提示基于全局解，固定线索不可改，支持撤销。
## V0–V3
V0 完整候选行枚举，按部分列候选剪枝，同时禁止重复行、完整重复列；空棋盘可发现多解，不合法三连拒绝。V1 固定种子逐格删提示，只有唯一才保留删除；6×6两关、8×8两关实际验证唯一。V2 完成三态编辑、边框冲突、行列计数、提示、撤销和关卡选择。V3 自包含HTML，单测实际四关完整规则、Chromium真实逐格验收、手机宽度和标记编辑。
## 三项核实依据
- [Simon Tatham Unruly](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/unruly.html) 列出等数、三连禁及唯一行列可选规则；本作固定启用唯一行列。
- [Binario 项目](https://github.com/cheatsnake/binario) 描述 Takuzu 三规则。
- [Binoxxo solver](https://github.com/peteryland/binoxxo) 区分基础规则及唯一行列变体。本项目原创生成关卡与实现，不移植素材源码。
## 复现
python build.py；node --test test.cjs；CHROME_BIN=<Chromium executable> python browser_test.py。只验证有限4关的唯一性，不保证仅由无猜测演绎解决；切关丢弃未完成状态。作者自测。
