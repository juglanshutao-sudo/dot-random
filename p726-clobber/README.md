# P726 邻格吞子
需求：公开棋类规则、教学/竞赛场景，双人离线同设备短局。与 P710 Teeko 无吃子胜形、P566 九子棋成磨后移除不同，Clobber 唯一动作是相邻敌棋正交吃子，无合法动作即输。
- https://boardgamegeek.com/boardgame/23864/clobber — 游戏规则与公开评介。
- https://project.dke.maastrichtuniversity.nl/games/games_clobber.htm — 游戏与AI研究竞赛背景。
- https://slmath-production-assets.sfo3.digitaloceanspaces.com/attachments/media/news/emissary/2002-02.pdf#page=1 — 数学研究机构的 Clobber 题目与规则。
本作两种棋盘4×4、5×6，黑先，无AI。V0 无模型红测；V1 状态机/非法动作/有限终局；V2 独立枚举全部3×3三值棋盘及双方行动，核对39,366状态和所有合法转移；V3 两真实 Chromium 视口完整终局、撤销、尺寸切换、非法防护。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
