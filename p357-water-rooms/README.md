# 水箱列阵
4×4原创四个连通水箱布局，固定种子合并相邻区域生成，水位按箱现存水平层全填该层及以下，允许空箱。行列计数源自合法解，枚举每箱水位选取唯一解，另对全部65536二值湿格板完整验证唯一（同箱同高、下层全湿）。提示纠正一个箱，撤销复原；湿格点击排该层及以上。
- [Puzzle Aquarium原始在线规则](https://www.puzzle-aquarium.com/aquarium-rules.html)
- [Kawu水位规则](https://kawu.com/aquarium/rules)
- [Math=Love公开校园数谜需求](https://mathequalslove.net/11x11-aquarium-logic-puzzles/)
V0红；V1布局/水位和全板唯一核验；V2点击填排/提示；V3双宽四关实际完成。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
