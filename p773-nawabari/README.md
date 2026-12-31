# P773 界格领地
需求：公开 Nikoli 逻辑谜题，玩家分割和练习。与 P181 Shikaku 面积数字不同，本题数字表示线索格的边界边数（0–4）。
- https://puzz.link/rules.html?nawabari= — 公开规则，矩形、恰一数字与边界数。
- https://www.janko.at/Raetsel/Nikoli/051.htm — Nikoli 第51期题型来源。
- https://gridpuzzle.com/nawabari — 公共解谜需求与规则。
原创4×4四关通过随机递归切分和每房线索产生；Python 按线索顺序精确覆盖检索唯一；JS 以首个未覆盖格作独立搜索，枚举100种矩形后核验所有解。V0 核心缺失真实红测；V1 JS唯一性与边界计数；V2 Python独立生成；V3 双尺寸实际解完四关。数字0合法，1×1房数字4。
复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
