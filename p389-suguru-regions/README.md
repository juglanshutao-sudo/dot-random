# 区域相邻
4×4原创新四关Suguru/Tectonic，连通房间1..n各一次，任意八邻（含斜角）不得重复。候选房布局含预置连通块与固定种子相邻合并，实际选定四种布局均为4格房，合法解逐个去线索保唯一；独立房间排列+八邻完整枚举验4唯一。锁题设，提示纠正唯一解一格，撤销。
- [Wolfram公开Suguru解法需求](https://community.wolfram.com/t/solving-suguru-tectonic-puzzles/10440)
- [Ujem规则及在线互动](https://ujem.games/games/suguru/en/)
- [OK Games Tectonic规则](https://okgames.site/blog/suguru-tectonic-rules/)
V0红；V1独立房排列和八邻唯一；V2房框数字界面；V3共享锁双宽四关实解。node --test test.cjs；python build.py；flock /workspace/shared/dot-random-b25-author-chrome.lock env CHROME_BIN=实际Chromium python browser_test.py。
