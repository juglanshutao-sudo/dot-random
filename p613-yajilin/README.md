# P613 箭环谜阵 v0.1.0
需求：传统箭环纸笔谜在触屏上练习计数、黑格隔离与单闭合环。可切换黑白格与连线编辑。
实际规则参考：
- https://www.nikoli.co.jp/en/puzzles/yajilin/ — 原规则
- https://ukpuzzles.org/ukpl/library/Yajilin%20Puzzle%20Guide.pdf — 独立规则学习
- https://www.atlasobscura.com/articles/puzzle-monday-yajilin — 经典谜题应用
四个原创4×4关，2–5线索，1–3黑格，8–12格单闭环。数字计箭头方向直到边界黑格，穿过其他线索继续计；黑格不可正交相邻，剩余所有非线索格各恰有2条正交边且全连通。涂黑会移除有关边；连线模式点两邻格切换边，选中自动移动；提示先删除错误再补一个正确标记/边。没有使用现成谜题。
V0 模块缺失红测；V1 核心；V2 Python 独立先枚举4×4所有简单环、选线索后枚举验证唯一；JS 遍历黑格子集及剩余白格Hamilton环验证，每关唯一。初始生成题中有过短环，保留 initial-easy-levels.json，修订筛选为更长8格以上后重测。V3 实际 Chromium 1440/320 手画四关黑格及每支边、撤销/提示、无溢出。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
