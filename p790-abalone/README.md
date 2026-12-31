# P790 六珠推界
需求：公开桌游与游戏AI研究、双人本地同屏。与 P342 Hex 路径连接、P742 Yavalath 三连四连、P774 Quixo 方块推移不同，Abalone 同线力量优势推击，推出6珠即胜。
- https://foxmind.co.il/wp-content/uploads/2021/10/ABALONE_CLASSIC_RULES_EN-FM-p.pdf#page=3 — 出版规则，1–3直线、侧移、Sumito、边缘推出。
- https://gamescrafters.berkeley.edu/games.php?game=abalone — 高校规则研究。
- https://en.boardgamearena.com/gamepanel?game=abalone — 公众桌游需求、标准规则。
标准轴坐标61格、14对14、黑先，选连续直线1–3珠、六向同步移动；同线仅2v1/3v1/3v2，敌链后空或出界，己珠不可出界；侧移不推。原创练习局14黑9白，黑已推出5白，便于演示第六珠；非真实对局历史，不设AI/限时或重复裁定。V0 无核心真实红测；V1 规则和六珠终局；V2 独立坐标字典平移核验500随机棋盘中所有所枚举连组方向；V3 真实 1440/320 标准局与练习局实际完整推击/撤销。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
