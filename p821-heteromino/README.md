# 异形三格 · Heteromino
四个原创遮挡盘面。相同平移归一化形状不可边接触，允许不同朝向；无外部依赖。
需求：公开玩家在 [Puzzling SE](https://puzzling.stackexchange.com/questions/103997/heteromino-introduction) 讨论解题法；[Puzzles for Progress](https://www.puzzlesforprogress.net/post/36-heteromino-the-king-s-tour-spiral) 提供谜题，说明教学与练习实际场景；规则核对 [Janko / Naoki](https://www.janko.at/Raetsel/Naoki/Heteromino.htm)。
V0 核心未实现测试真实失败；V1 JS 穷举；V2 独立 Python 最少候选回溯生成四个唯一解；首轮4×4仅一个黑格未搜到，改用更多遮挡，未声称不可解。V3 离线交互、撤销、检查和窄屏。运行 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
