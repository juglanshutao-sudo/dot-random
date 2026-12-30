# 四方翻棋
4×4原创合法残局：从中心4珠常规开局固定种子走3–6步得到四布局；八方向连续夹棋，自动跳过无步方，双无步终局计子。双方最优为黑−白最终差的完整递归minimax（缓存）；独立线性偏移oracle复算。此为小型规则实验，非8×8比赛。
- [WOF官方英文规则](https://www.worldothello.org/about/about-othello/othello-rules/official-rules/english)
- [WOF公开赛事需求](https://www.worldothello.org/about/tournaments/world-othello-championship/woc-rules)
- [WOF Reversi历史和跳过区别](https://www.worldothello.org/news/47)
V0红；V1完整合法翻子/跳过/minimax与独立oracle；V2小局交互；V3双宽四局终局、撤销提示。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
