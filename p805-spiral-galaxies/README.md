# P805 星系回旋
需求：公开 Nikoli 对称逻辑谜题与数学研究，四关含非矩形星系；P773 边界数矩形分割不等于中心180°对称。
- https://www.gmpuzzles.com/blog/spiral-galaxies-rules-info/ — 谜题正式规则和历史。
- https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/galaxies.html — 公开解谜软件规则。
- https://martindemaine.org/papers/SpiralGalaxies_MOVES2017/paper.pdf#page=1 — 公开数学研究中心对称多格区域及唯一性。
4×4原创新关：Python枚举所有连通中心对称多格区域，包含中心接触格，随机精确铺满并按中心唯一搜索；JS独立以对称伙伴为集合枚举各中心所有可能区域和精确覆盖。V0 模型缺失红测；V1 JS 唯一性与镜像；V2 Python独立生成；V3 双宽真实Chromium 四关解完。使用字母分配同一中心而非画边，自动同步对称伙伴，必须最后连通且全覆盖。
复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
