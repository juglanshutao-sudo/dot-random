# P678 最后一块
需求：组合博弈课程的双人即开即玩演示，提供3×4、4×5、5×6，禁止毒块，实际轮换、终局、撤销、复盘。无 AI 对手或通用最优解承诺，原创巧克力图形。打开 index.html 即可本地游玩。
规则：左上毒块、选格与右下所有剩余格删除，只剩毒块时下一位输。参照如下（部分采用左下坐标，旋转/翻转等价）。
- https://gamescrafters.berkeley.edu/games/puzzles/software.php?game=chomp — 博弈动作和毒块终局。
- https://pi.math.cornell.edu/~mec/2003-2004/graphtheory/chomp/howtoplaychomp.html — 数学课堂活动及棋盘尺寸。
- https://www.cs.gettysburg.edu/~tneller/games/chomp/chomprules.pdf — 原规则教学、矩形咬法。
V0 缺核心红测；V1/V2 用独立显式格点集合过滤 oracle 全枚举 4×5 248 个含回合的可达状态、2233 个转移，验证终局和毒块；V3 两真实 Chromium 视口实测双方胜出、撤销、重开、尺寸切换。复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
