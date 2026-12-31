# P646 五连夹击 v0.1.0
需求：双人本地五连策略加入夹对吃子，区别普通五子棋，训练两种胜利条件。
实际规则参考：
- https://winning-moves.com/images/Pente_Rules_2022a.pdf — 实物规则，五连/五对/自陷不捕
- https://www.pente.net/instructions.html — 两种胜利、自动移除夹对
- https://www.cs.drexel.edu/~popyack/Courses/AI/Sp07/assignments/HW5/Pente_rules.html — 首手中心与夹吃
- https://renju.se/rif/pente.htm — 五或更多连续棋、赛事开局变体
原创9×9小棋盘，米先中心；其余自由落任一空交点。新己子与既有己子正交/斜夹两连续敌子时捕，多方向同时；落入对方夹阵不自动自杀；累计捕获≥5对或横竖斜连续≥5立即胜，满盘无胜则和；撤销每一步含捕获。省略比赛开局限制，非标准大棋盘。
V0 核心缺失红测；V1 实现；V2 独立检查所有己子是否相距3格夹对与全板五段扫描，180随机/偏好捕获策略终局9363步，903捕对，93米87蓝，96五连84五对终局。V3 实际Chromium1440/320两种胜法完整重放（18/28动作），首中心限制/撤销/重置/无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
