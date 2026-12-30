# 围线双人局
双击 index.html，双人本机轮流点空边。封一格或两格加分并保留轮次；填完终局。2/3/4格边长，撤销一步恢复整个状态。
真实参考及需求：[Berkeley GamesCrafters规则](https://gamescrafters.berkeley.edu/site-legacy-archive-sp20/games.php?game=dotsandboxes)、[University of Washington 博弈课程](https://sites.math.washington.edu/~riliu/480/notesse1.html)、[University of Chicago 活动册](https://college.uchicago.edu/sites/default/files/2024-09/WW%20Activity%20Book%20Sans%20Contest.pdf)（真实课堂及家庭游戏需求）。原创界面，没有商业资源。
V0 先写单封、双封、合法走步、终局及撤销测试，红灯记录；V1 纯状态模型；V2 双人棋盘交互；V3 实际双宽测试完整棋局及双封。复现 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
