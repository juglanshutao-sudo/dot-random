# P806 翻环五连
需求：公开 GIPF 系列策略棋，双人离线同屏。P790 Abalone 直线推珠、P774 Quixo 推方、P742 Yavalath 落子三连输，均不涉及环移动及标记翻色和移环得分。
- https://www.gipf.com/yinsh/rules/rules.html — 官方完整规则：51标记池、5环、白先、跨连续标记后首空停、翻转、五连移环、双方成线行动方优先、第三环胜和耗尽判分。
- https://www.riograndegames.com/games/yinsh/ — 官方发行与游戏需求。
- https://desktopgames.com.ua/games/8867/YINSH_rules_eng.pdf#page=3 — 英文规则手册。
85交点（六角半径5去6角），标准10环依次放置。显式阶段 place/move/row/ring/end，长行可选任一连续5窗口，移后若还有己行继续，随后对手先清行再移动。池耗尽在清除后比较分数。双人本地无AI，练习局是规则局面非历史对局。若没有合法移动，不擅自设置官方未说明的判定。
V0 核心缺失红测；V1 放置、跨标记、五连、优先第三环；V2 独立端点扫描、600行扫描、耗尽判分；V3 双宽实际放置/移环/跨标记/五连及移第三环获胜、撤销。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。

V2 另实测两个不相交己方五连必须逐次清除并移两个环，然后对方清除其五连再行动；六标记长连的重叠窗口只移其中连续五枚及一个环，保留第六枚。
