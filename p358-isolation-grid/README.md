# 孤岛棋局
Isolation/Isola小版：八方邻格移动一格后移除任意空格，原位置允许移除，先无合法移动败；3×3同屏双人或蓝AI（按钮执行），4×4双人。明确不是长程皇后规则。3×3精确递归minimax/缓存与独立数组oracle起局核对。无赌注，撤销未完成步或完整回合。
- [BGG Isolation原始规则介绍及玩家需求](https://boardgamegeek.com/boardgame/1875/isolation)
- [World abstract games Isola规则](https://jpneto.github.io/world_abstract_games/isola.htm)
- [Parlett abstract Isolation变体（区别移动规则）](https://parlettgames.uk/katarenga/isolation.html)
V0红；V1合法动作+独立minimax；V2分步移动/移除；V3双宽三种完整对局。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
