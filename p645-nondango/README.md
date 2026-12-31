# P645 团子排阵 v0.1.0
需求：在手机触屏体验区域单黑和横竖斜三连禁制的逻辑推理。
实际规则检索：
- https://puzz.link/rules.html?nondango= — 区域及三连规则
- https://eurocg2024.math.uoi.gr/data/uploads/paper_01.pdf — Nondango NP完全论文
- https://sumo.stanford.edu/pdfs/mathmingle/MathMingle_May13th2016.pdf — 纸笔谜题与空格中断
- https://www.cross-plus-a.com/html/cros7ndng.htm — 规则确认与Nikoli归属
每个区域恰黑一个现有圆，任意横竖斜连续三个相邻格均有同色圆则非法，空格中断；无圆不可编辑。四个原创4×4关，区域连通，点圆切换、撤销/提示一步。
V0 模块缺失红测；V1 首版 Python 两变量赋值语法错误、无有效JSON导致测试报错，保留 generator-syntax-red.txt / generator-v0.py.txt / v1-invalid-json.txt 及初版浏览器失败记录；修正后 Python 按区域选一个黑圆穷举，JS独立遍历每个圆黑白掩码，四关唯一。V3 实际1440/320 Chromium 手动四关通关，撤销/提示、无横溢出。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
