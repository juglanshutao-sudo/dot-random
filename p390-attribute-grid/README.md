# 四象接力
四二元属性组合16独立棋子，原创颜色/字母/点数/箭头图符。玩家1先给玩家2选择一个未用棋子，对方放任一空格，自动检查4行4列2对角线是否共享任一属性（含值0及值1），未胜由放棋者选下一个给对手。满盘无胜平局；可逐选择或放棋撤销。不采用商业竞赛的叫出规则、无赌注、不复制任何美术，抽象规则参考如下。
- [Gigamic公开四属性抽象规则](https://en.gigamic.com/modern-classics/1049-quarto-3421271300410.html)
- [Berkeley GamesCrafters数学规则](https://gamescrafters.berkeley.edu/site-legacy-archive-sp20/games.php?game=quarto)
- [BoardGameArena公开玩法需求](https://en.boardgamearena.com/gamepanel?game=quarto&howtoplay_seemore=)
V0红；V1独立四属性线检测/非法回合；V2原创棋子对弈；V3双宽三种方向真实获胜和撤销。node --test test.cjs；python build.py；共享flock author lock。
