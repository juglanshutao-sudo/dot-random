# 三石移阵
本机双人、原创棋子图形。每人3颗，在3×3九点轮流放棋，任一标线三连胜。放完六颗后仅沿标线单步到空邻点；主对角线相邻含中心与角，非主对角线禁止。自定和局约定：下一方无移动和局、同棋面与同一行动方累计3次和局，胜优先；撤销恢复状态和重复计数。
核实参考及公开需求：[美国 NPS 博物教育游戏](https://www.nps.gov/morr/learn/kidsyouth/3-men-s-morris.htm)、[Cambridge NRICH 游戏数学活动](https://nrich.maths.org/games/yih-or-luk-tsut-ki-or-three-mens-morris)、[Museum of Dufferin 教程](https://www.dufferinmuseum.com/wp-content/uploads/9-Mens-Morris.pdf)（真实课堂/博物馆需求）。
V0 先写胜负与移动边规则测试、无实现红灯；V1 状态机含历史；V2 双人棋盘和可移动点提示；V3 实测双宽放/移棋、重复和局、撤销重开。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
