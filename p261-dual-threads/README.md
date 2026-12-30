# 两色经纬
4个原创4/5/5/6 Yin-Yang固定种子谜题。黑白均非空、各自正交连通，禁2×2任何全色。双梳形完整可行初始解随机翻转，保持约束；逐个删除线索，全部0/1搜索、部分可达和2×2剪枝，只保留唯一解。未保证纯逻辑人力难度。真实锁定题设、撤销、提示。
- [Puzzle Yin-Yang](https://www.puzzle-yin-yang.com/yin-yang-rules.html) 三规则在线玩法
- [World Puzzle Federation booklet](https://worldpuzzle.org/wp-content/uploads/2026/09/WPC2024_IB_v2.1.pdf#page=61) 竞赛谜题需求
- [Ropeko puzzle index](https://logic-puzzles.ropeko.ch/php/db/puzzle.php?id=124) 规则及竞赛索引
V0先红双连接和唯一/2×2；V1生成和全枚举；V2填色、撤销及提示；V3真两宽全关。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。双击离线，无外部关卡。
