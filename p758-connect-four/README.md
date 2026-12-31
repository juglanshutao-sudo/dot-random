# P758 落子四连
需求：公开经典棋类双人对弈及组合博弈研究。不同于 P710 Teeko 自由放置/移动和2×2胜形、P742 Yavalath 六边棋三连输，本作具有重力落子限制。非商业原图。
- https://www.hasbro.com/common/instruct/ConnectFour.pdf#page=2 — 标准7列6行规则。
- https://tromp.github.io/c4/connect4_thesis.pdf#page=1 — Allis 棋类求解论文，真实研究需求。
- https://ec.europa.eu/programmes/erasmus-plus/project-result-content/9fa79d5d-ecee-4b1b-a154-9647e7097dc9/Math-GAMES%20IO1%20EN.pdf#page=37 — 数学游戏教学场景。
双人本地、无AI，红先。V0 缺模型真实红测；V1 核心重力落子、满列、标准四方向胜负；V2 独立69个窗口及3000随机合法对局，保留四方向及满盘和棋实际序列 fixtures.json；V3 真 Chromium 两尺寸全部终局和交互。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
