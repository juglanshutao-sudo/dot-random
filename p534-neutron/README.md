# P534 中子轨道 v0.1.0
需求：两人短时策略对局，练习强制滑行和中子抢夺，手机可操作，无联网对手/AI。
参考（实际网页核实）：
- https://jpneto.github.io/world_abstract_games/neutron.htm — 首回合例外、最大步、无法完成回合
- https://maisondesjeux.fr/wp-content/uploads/2018/11/NMP-Plexi_Neutron-anglais.pdf — 实物棋盘规则、双方底线
- https://www.rulespal.com/neutron/rulebook — 8方向、无吃子、胜负
- https://boardgamegeek.com/boardgame/6978/neutron — 现实双人游戏需求
蓝在上先行、橙在下。首回合蓝只移士兵；之后每回合先中子再己方士兵。8方向必须走到最远空格，不能穿越棋子，无吃子。中子到任一底线立即该方赢；不能完成任一阶段立即对手赢。未添加循环和棋规则；无限循环可由玩家自行结束/重置。撤销单步（非整回合）。
V0 模块缺失红测；V1 核心实现，先前测试误把0→10认为最远，真实最远15；保留 v1-wrong-oracle.txt 与历史脚本 .txt，修正测试而非核心；V2 独立枚举全部可能终点及中间阻碍核对 150 固定随机完整对局 1628 步、蓝90橙60，随机策略不是博弈强度；V3 1440/320 Chromium 实际两种终局重放、撤销/重置/目标标示。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
