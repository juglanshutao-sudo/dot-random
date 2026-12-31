# P789 黑方连白
需求：公开逻辑谜题竞赛和玩家题库。P437 Kurotto 也计算相邻黑团总面积，但本作新增黑团必须为实心正方形、白格全部连通以及问号必须临黑约束，原题规则不同。
- https://www.cross-plus-a.com/html/cros7tsku.htm — Tasukuea 黑平方、白连通、问号和数字规则。
- https://www.janko.at/Raetsel/Tasukuea/index.htm — 公开解谜题库、规则。
- https://gp.worldpuzzle.org/sites/default/files/Puzzles/2019/2019_PuzzleRound8.pdf#page=15 — WPF正式比赛 Tasquare 规则。
原创4×4四关，每关至少有2×2黑方；Python 枚举满足黑方形/白连通的掩码并按线索签名筛到唯一，JS 独立洪泛逐关全枚举262144掩码验证。边界共边的不同黑团面积只加一次。V0 缺核心真实红测；V1 JS验收；V2 Python独立生成；V3 两尺寸真Chromium 解完四题和撤销。
复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
