# P549 岛屿边界 v0.1.0
需求：四格纸笔岛屿谜题的手机交互练习，训练区域内部连通及跨邻域数量约束。四个原创4×4关卡，每个含未给数的区域。
规则检索核实：
- https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?chlang=en&id=0005PX&loesung=Submit+solution+code&print=true&submit_loesung=Submit+solution+code — 标准 Shimaguni 完整规则
- https://cross-plus-a.com/puzzles.htm — 同数量地区禁止邻边、黑格跨边约束
- https://deusovi.github.io/puzzlefiles/planetary.html — 标准岛屿规则复核
- https://www.nikoli.co.jp/en/puzzles/ — Nikoli 官方谜题系列总览（未取得 Shimaguni 独立官方规则页，不把该链接当具体规则）
每区至少一黑格；给数必须满足；所有黑格在区内正交连通；任何正交相邻的两区黑格总数不同且跨边两格不可都黑。角接触允许。点格涂黑/恢复，撤销一格，提示仅修正一格，检查。
V0 Node 模块缺失；V1 规则；V2 Python 区域连通子集枚举、移除部分线索并复查唯一；JS 全板 2^16 枚举，每关唯一。V3 Chromium 1440/320 手动通关4关、撤销、提示、无溢出。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
