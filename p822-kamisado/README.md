# 八色龙塔 · Kamisado
完整单回合双人规则，标准棋盘配色据出版社图片转录；原创文字化棋子与用户界面。黑先；只含初始单回合，不含多轮比赛的 Sumo 晋升、推塔及重新摆阵。
规则核查：[Yucata](https://www.yucata.de/en/Rules/Kamisado2) M1–M8 / T1–T2；[Oxford Games](https://oxfordgames.co.uk/shop/kamisado/) 目标与跳过机制；[Burley Games](https://www.burleygames.com/product-page/take-it-easy-the-dutch-edition) 棋盘图色序；实际需求 [BoardGameGeek](https://boardgamegeek.com/boardgame/38545/kamisado) 玩家棋局与 AI 练习。
V0 未实现失败；V1 400 对局；V2 独立逐目标格检查1000对局，记录堵塞跳过及死锁出现次数；V3 离线双人操作和撤销。运行 node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
