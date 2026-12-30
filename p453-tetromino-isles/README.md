# 连岛拼四格
本地双击 index.html，原创4关5×5 LITS。选涂黑、标白、擦除，提示一格或撤销。每区域恰有一个L/I/T/S四连格（旋转镜像同型），全部涂黑格正交连通，禁止黑2×2，异区域同型四连格不可共享边。全格明确黑白后核对。区域数与局部形状即时可看。
种子453随机生长四个连通区域；Python以八重对称规范化识别四种四连格，逐区域组合穷举，候选组合量864/120/540/224，各唯一。JS独立以连通、外包矩形、度数和最大行列计数分类，另行完整枚举验证四关唯一。未复制已有题目。
## 核实参考与需求
- [Nikoli 官方 LITS](https://www.nikoli.co.jp/en/puzzles/lits/) 题型与规则。
- [Grandmaster Puzzles LITS](https://www.gmpuzzles.com/blog/lits-rules-and-info/) 同型边接触条件及不同难度的玩家需求。
- [Puzzle-LITS online](https://www.puzzle-lits.com/lits-rules.html) 在浏览器解题的真实需求。
## V0–V3
V0 独立形状与唯一测试先写，无模型红灯；V1 原创生成实际四题；V2 双重独立形状分类和穷举；V3 双宽真实四关完整解题、撤销提示重开。
复验 python generate.py; node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
