# P774 推方成线
需求：公开双人策略棋及桌游玩家。与 P758 重力落子四连、P710 Teeko 移动胜形不同，本题需选择外围方块并从同一行/列端点推入形成五连。
- https://export.gigamic.com/wp-content/uploads/2021/01/INS-RULES_QUIXO_03-2017.pdf#page=8 — 正式出版者规则，敌方五连优先判行动方输。
- https://en.gigamic.com/modern-classics/105-quixo.html — 官方桌游介绍。
- https://www.cs.brandeis.edu/~storer/JimPuzzles/ZPAGES/zzzQuixo.html — 高校公开游戏规则，角部两端、边部三端。
采用双人单局，X先，自动宣布胜负，取消选择/撤销；不自动处理重复局。V0 无核心实际红测，V1 边角端点、段推移与非法防护，V2 独立 row/column splice 和五连扫描验证4000随机游戏，保留己线/敌线/双方同时成线最短实际样本，V3 两尺寸真实浏览器执行三类终局。
复现 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
