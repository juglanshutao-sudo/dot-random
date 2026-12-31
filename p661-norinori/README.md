# P661 骨牌暗岛 v0.1.0
需求：区域黑格数量与跨边骨牌隔离逻辑谜，适合手机触屏。
实际检索：
- https://www.nikoli.co.jp/en/puzzles/norinori/ — 原版规则
- https://www.cross-plus-a.com/html/cros7nori.htm — 跨区域骨牌
- https://www.janko.at/Raetsel/Norinori/index.htm — 骨牌不能正交相邻、斜接允许
每区恰黑两格，每黑格恰有一个正交黑邻居（因此每分量恰二格）；骨牌可跨区。四个原创4×4关均至少一跨区骨牌且唯一解，点格切换，!标当前邻接异常，撤销/提示一步。
V0 核心缺失红测；V1 规则实现；V2 Python 按区域二元组选取穷举生成唯一，JS独立全板262144黑白掩码枚举，4关唯一；V3 Chromium1440/320实际通关四关/撤销/提示/no overflow。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
