# 色域汇流
Flood-it固定左上源点，四原创4/5/5/6阶固定随机种子；颜色符号，连通区，动作/撤销，BFS确切最少步与提示。不增长但改色操作可省去，因为相同块再次改色与直接改色等价，故BFS只含相邻颜色扩展，首次到全局即严格最少；200000状态熔断，不适用于任意大棋盘。玩家可无增长染色并计步。
- [Simon Tatham Flood](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/flood.html) 公共玩法、起点、求解器局限。
- [Clifford et al. 数学论文](https://people.maths.bris.ac.uk/~csxam/papers/floodit.pdf#page=1) 最少步数NP-hard。
- [Radboud University SAT分析](https://www.cs.ru.nl/bachelors-theses/2020/Milan_van_Stiphout___4596269___Flood-It_as_a_SAT_Problem.pdf#page=5) 最优路线教学研究需求。
V0先红最短小局/源块/四关重播；V1 BFS；V2颜色、实时最少步与撤销提示；V3两宽真实全解。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。双击离线。 
