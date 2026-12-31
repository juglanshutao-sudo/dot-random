# P725 运河之眼
需求：四关原创轻量逻辑解谜，连续视线计数、连通和2×2约束组合。P709 的黑格禁止邻接、白格连通、真假箭头与本作规则相反；P693 精确距离亦不同。
- https://www.gmpuzzles.com/blog/2016/07/canal-view-by-prasanna-seshadri/ — 原作者规则与公开谜题。
- https://gp.worldpuzzle.org/sites/default/files/Puzzles/2025/2025_PuzzleRound1.pdf#page=9 — 世界谜题大奖赛规则与需求。
- https://deceptivepuzzles.wordpress.com/rules/canal-view-rules/ — 连续黑格计数的示例。
原创四道4×4关卡，Python 独立枚举全部连通无2×2黑集并产生唯一解。JS 遍历全部65536掩码验证每关唯一，数字格不可涂黑，未标格按白处理。V0 无模型实际红测，V1 模型测试，V2 独立 Python 生成验证，V3 真实 Chromium 双视口离线操作截图。
复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。

P469 Cave/Corral 采用白色洞内连通、每个黑格经黑格到边缘，线索计白并包含自身；本作只有单一黑色运河连通、禁止2×2、计黑且不含数字格，拓扑与计数均不同。
