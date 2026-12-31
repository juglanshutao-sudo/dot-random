# P694 木瓶一击
需求：课堂和同桌双人组合博弈练习。打开 index.html，选7/12/16瓶，单击或选择双瓶向右，初始相邻才可击倒、空隙不合并；最后落子赢；撤销与落子记录；可选数学模式显示连续段和 SG 异或值。原创 SVG 瓶子。无 AI 玩家。
- https://gamescrafters.berkeley.edu/games/software.php?game=kayles — 标准 Kayles 原位置相邻。
- https://theory.stanford.edu/~blynn/play/summer.html — 分段和异或关系。
- https://people.math.sc.edu/lu/teaching/2017spring_576/note3.pdf#page=5 — 单段 Grundy 递推。
V0 核心缺失红测；V1/V2 独立 bitmask 直接全局递归，不用分段，比较全部4096个12瓶掩码及98304动作合法/结果；V3 两视口实际双人终局双方胜、跨间隙拒绝、分段、撤销、重开。复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
