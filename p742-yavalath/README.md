# P742 三线陷阱
需求：AI生成棋类设计的公开研究和桌游玩家，标准61六边格双人同屏。与 P342 Hex 两侧连通、P710 Teeko 四子小方形、P726 Clobber 吃子完全不同。
- https://www.nestorgames.com/rulebooks/YAVALATH_EN.pdf#page=1 — 正式出版者规则、三连输/四连优先以及首手交换。
- https://www.genetic-programming.org/hc2012/Browne-Paper-3-Yavalath-07.pdf#page=1 — 作者书章，规则、战术及交换。
- https://boardgamegeek.com/boardgame/33767/yavalath — 桌游公开条目需求。
采用轴坐标61格，白先，首着后第二位玩家可交换颜色，所有权翻转而下一色仍黑；双人版，满盘未决和。只需检查最新棋子所在三轴，因为先前未结束。V0 模型缺失红测；V1 标准盘、交换、四连优先、三连输、终局；V2 独立枚举三/四连窗口与一万样本最近一步验证；V3 双尺寸真实浏览器。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
