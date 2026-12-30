# P581 四风引路 v0.1.0
需求：纸笔箭头覆盖谜题在触屏中直接选数字和端点，练习覆盖与数量推理。
实际检索参考：
- https://www.cross-plus-a.com/html/cros7fwn.htm — Four Winds 横竖规则
- https://gp.worldpuzzle.org/sites/default/files/Puzzles/2020/2020_PuzzleRound4.pdf — WPF谜题竞赛说明
- https://www.ukpuzzles.org/forum/viewtopic.php?t=2258 — 规则和求解讨论
每数字四向直线总长度等于给值，每空格恰好覆盖一次，不能跨数字或重叠。只选四正交方向，不含八方向变体。四个原创4×4谜题均唯一。选择数字再点同方向末端可更改箭，重复端点删除该箭，清除/撤销；提示先清错箭再补一支正确箭。
V0 缺模块红测；V1 规则实现；V2 Python 枚举每个原点所有可行射线组合，按指示数字签名查唯一覆盖；JS 独立按每个方向和每个原点剩余长度枚举，四关均唯一；V3 Chromium 1440/320 实际4关手动逐支箭通关，撤销/提示/无溢出。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
