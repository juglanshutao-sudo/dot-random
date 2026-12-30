# 珠径成环
原创4×4 Masyu式四关。枚举全部简单闭环：最小顶点为起点、限定方向防双计数；有效珠型由环中三点转弯和相邻点转弯特征计算。从不同满足双珠型的环产生全部线索，逐条删除保持唯一。提示纠正唯一环的一条边，非纯逻辑解说。
- [Nikoli合作公开规则](https://images.atlasobscura.com/uploads/puzzles/AO_Masyu_Nikoli_7-18-22.pdf#page=1)
- [Puzzler规则说明](https://www.puzzler.com/puzzles-a-z/masyu)
- [公开每日Masyu谜题需求](https://masupuzzle.com/masyu/)
V0唯一环测试红；V1完整环枚举与珠规则；V2边按钮撤销提示；V3双宽四关实玩。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
