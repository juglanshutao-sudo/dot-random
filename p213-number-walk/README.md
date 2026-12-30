# 数字漫游线
Numbrix规则，4个原创4/5/5/6阶固定题。正交连续1…N²，全部格恰一次；由蛇形Hamilton路径端点回接变形，逐次删除线索并用精确DFS枚举仅保留唯一解，起终点锁定。必要距离及奇偶剪枝，完整枚举。提示/撤销/实时线段，不声称任何人力解题难度。
- [Parade 创作者规则](https://parade.com/130860/marilynvossavant/faq/) 提示、数字路径、玩家反馈。
- [Parade Numbrix](https://parade.com/parade_numbrix/numbrix-9-december-20-12/) 唯一解及正交规则。
- [Math in USA 教学谜题](https://www.mathintheusa.com/Puzzle%204.pdf) 学习使用和正交路径需求。
不取外部关卡；V0先红唯一性、对角和重号；V1路径、回溯；V2数字/撤销/提示、路径图；V3真Chrome双宽全关。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py；双击离线index.html。
