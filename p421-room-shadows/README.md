# 隔室藏影
双击index.html，房间边缘粗线。黑格计数、黑正交不相邻、白格正交连通及白直线不能跨2道房界。每关均完整数字，四关原创矩形房间布局，Python全65536填法按线索归组选择唯一，JS独立枚举复核。提示只能揭示一格，撤销、重开。
核实规则及公开需求：[Nikoli 官方玩法](https://www.nikoli.co.jp/en/puzzles/heyawake/)、[Springer 研究应用 Heyawake connectivity](https://link.springer.com/article/10.1007/s00354-022-00155-5)、[RollForFantasy RPG谜题介绍](https://rollforfantasy.com/puzzles/heyawake.php)（存在实际玩法分享及教学需求）。
V0 先写唯一性/规则测试无模型红灯；V1 Python穷举并输出关卡；V2 JS独立验证/交互；V3 双宽真实四关解、撤销、提示。复验 python generate.py; node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
