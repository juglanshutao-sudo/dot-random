# 双堆轨迹
Wythoff组合取子游戏（无赌注），每次可取任一堆正整数数量或两堆等量，取最后一颗者胜。两堆0–20且开局非全零；441状态自底向上DP，独立黄金比Beatty判据全部核对。可胜提示到对手必败格，必败时给合法步。选择初值未确认不改当前局，撤销复原。
- [MathWorld Wythoff Game](https://mathworld.wolfram.com/WythoffsGame.html)
- [University Gustave Eiffel公开题目](https://125-problems.univ-eiffel.fr/problem7.php)
- [Weizmann学术论文](https://www.wisdom.weizmann.ac.il/~fraenkel/Papers/WythoffExtensions.pdf#page=1)
V0红；V1DP与黄金比oracle；V2策略表/双人取子；V3双宽四局完整实际点击直至胜负。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
