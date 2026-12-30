# 岛数织图
标准 Fillomino，任意正交连通区域的同数字数目等于数字；同数字相邻即合并，允许无题设数字区域，值域1..N²。四原创3/4/4/5关以固定种子生成不冲突连通分块，逐步删除线索、枚举全域回溯只保留唯一解。部分约束：已成块不得超大小、可穿空格的最大可达区域不得不足；完整时精确验证。未假定只有题设数字，未保证纯逻辑人工难度。
- [Nikoli](https://www.nikoli.co.jp/en/puzzles/fillomino/) 原规则。
- [Simon Tatham Filling](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/filling.html) 数字交互。
- [Grandmaster Puzzles](https://www.gmpuzzles.com/blog/fillomino-rules-and-info/) 隐藏区、解题与发布规则；公开用户解题需求。
V0 先红唯一性、完整/部分约束；V1 全域验证和生成；V2 区域着色/撤销/提示；V3 两宽四关实际完成。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。独立离线，无外部素材。
