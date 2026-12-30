# 横竖争地
原创新四个4×4布局，竖先横后同屏双人。每回合占相邻二格且方向固定，无法再走者败。实际位图递归minimax与缓存；另以数组逐格递归 oracle 验两方向各起局和合法步；提示必胜首步或任意合法步（必败），不声称所有步均唯一。
- [Berkeley GamesCrafters规则](https://gamescrafters.berkeley.edu/games.php?game=domineering)
- [MSRI Domineering研究原文](https://library2.msri.org/books/Book42/files/lachmann.pdf#page=2)
- [公开对弈需求与19对局](https://play.abstractplay.com/games/domineering)
V0红测试；V1位图minimax及独立数组oracle；V2双人/提示；V3双宽四局打至终局。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
