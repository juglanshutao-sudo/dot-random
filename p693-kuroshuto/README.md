# P693 黑点测距
需求：短时独立逻辑练习、四个原创4×4关卡、数字的射线候选提示、撤销、检查。离线 index.html。每个数字 N 正交四方向恰距 N 格的位置中恰好一个黑；中间格不影响距离。数字格不黑、黑格不共边、白格（包括数字）全部四连通。未知检查按白；白标记辅助解题。
- https://www.cross-plus-a.com/html/cros7krut.htm — Kuroshuto 标准规则与白连通。
- https://sudoku.one/kuroshuto/kuroshuto-59 — 标准数字格、黑不邻接与距离。
- https://ihnnpuzzles.blogspot.com/2019/09/ — Kurochute 2019年9月13日原创谜题作者规则说明。
V0 缺核心红测；V1 JS 四关全部262144掩码穷举唯一；V2 Python 独立网格集合和扩展可达性，全枚举562个基本合法黑集再生成线索，恰一解。V3 两真实 Chromium 视口均逐关点击解完、撤销、检查、候选高亮、重置。复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
