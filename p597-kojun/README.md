# P597 阶序数阵 v0.1.0
需求：手机上的区域数字推理，练习相邻互异、同区唯一及竖直大小顺序的交叉约束。
实际检索：
- https://www.cross-plus-a.com/html/cros7kojn.htm — Kojun 规则及 Nikoli 起源
- https://puzz.link/rules.html?cojun= — 区域1..N及同区竖向
- https://www.wcpn.nl/wp-content/uploads/2023/03/3215-Cojun-BdL-3-20-3-23.pdf — 实际纸笔规则/赛事需求
每区 n 格恰好1..n一次，任意正交邻格数字不同；同区直接竖直邻格上大于下，非相邻不额外比较。固定数下划线不可改，先选格再填数，0清除，红提示已填冲突；撤销/提示修正一格/重置。四个原创4×4唯一解。
V0 缺模块红测；V1 规则；V2 Python 区域排列枚举，生成连通区域并删除线索直到满足唯一；JS 独立逐格枚举唯一，四关通过；V3 1440/320 实际手动填数通关四关、撤销/提示、无溢出。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
