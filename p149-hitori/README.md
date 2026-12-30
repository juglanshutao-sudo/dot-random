# 独数墨阵 P149
双击 index.html。Hitori四原创关：随机拉丁方重排、选非邻接且不破坏其余格连通的遮黑格、将其数字替换成同行列白格已有值。使用二元分支及重复/邻接传播、完整白连通校验，枚举唯一解。白未标当白验证，确认白仅辅助。提示保留明确标记进行完整解搜索。
## 参照
- [Nikoli Hitori](https://www.nikoli.co.jp/en/puzzles/hitori/)：三条原始规则。
- [Simon Tatham Singles](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/singles.html)：触边、连通、标记规则。
- [UCLouvain Model and Play Logic Puzzles within Ludii](https://perso.uclouvain.be/eric.piette/master/2024%20-%20Model%20and%20Play%20Logic%20Puzzles%20within%20Ludii.pdf)：真实研究/教学约束建模需求，独立生成。
## 迭代
V0 逻辑生成、连接、完整搜索及单测；V1 数字矩阵；V2 墨格/圈标、提示/冲突/撤销；V3 真浏览四关解完、触边冲突、撤销、双屏。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
