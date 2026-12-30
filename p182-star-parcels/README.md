# 星区观测站 P182
双击 index.html 离线。每行、列、连通彩区恰一颗星，王步相邻禁。四个固定种子原创关卡，从合法星位置逐步生长正交连通区，枚举行列区域组合并仅保留唯一解。非两星版本；未保证特定人类推理难度。
## 核实参照
- [Grandmaster Puzzles](https://www.gmpuzzles.com/blog/star-battle-rules-and-info/) 规则、竞赛来源与教程。
- [Puzzle Baron](https://starbattle.puzzlebaron.com/) 已有大量独特在线题及用户竞赛需求。
- [Krazydad](https://krazydad.com/starbattle/) 在线、打印谜题及规则。
不取任何外部关卡或素材。V0 先红唯一性/区域连通/冲突；V1 固定种子生成；V2 排除/撤销/提示和冲突；V3 真Chrome四关双宽。node --test test.cjs、python build.py、CHROME_BIN=/path/to/chromium python browser_test.py。
