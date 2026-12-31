# P757 寻珠罗盘
需求：公开日本逻辑谜题和解谜社区。P709 Yajisan-Kazusan 允许线索黑化且白格连通；P725 Canal View 是连续可见计数且黑格连通。Shinro 不要求连通、八向射线至少一珠、行列总数固定。
- https://www.mscroggs.co.uk/puzzles/120 — 箭头指向至少一个洞且箭头本身无洞。
- https://www.solitaire.org/daily-shinro/ — 公开玩法、八方向、行列数及需求。
- https://www.researchgate.net/publication/220867169_Evolutionary_Algorithm_for_Generation_of_Entertaining_Shinro_Logic_Puzzles — Shinro生成研究及题目设计需求。
本作缩小为4×4、每关5珠；Python 独立枚举C(16,5)=4368种组合，以行列计数和箭头射线筛选出原创四关唯一解；JS全遍历262144掩码核对。V0 缺核心真实红测，V1 JS规则，V2 Python独立生成，V3 真实浏览器双宽度完成四关。
复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
