# 黑团量尺
原创四关 4×4 Kurotto。双击 index.html，选择涂黑、标白、擦除工具，可撤销、重开、单格提示；所有非圆格标记后核对。圆数为所有与圆格共享边的黑色连通块并集面积，不能涂黑圆格，也不重复计同一块。
以固定随机种子437选择七个圆格和唯一线索组合，Python反复并集合并法穷举各512分配；JS独立洪泛算法枚举同样512分配。只证明这四关唯一，不作大尺寸性能承诺。 
## 核实参考与需求
- [Nikoli 官方 Kurotto](https://www.nikoli.co.jp/en/puzzles/kurotto/) 规则。
- [Grandmaster Puzzles Kurotto](https://www.gmpuzzles.com/blog/kurotto-rules-and-info/) 独立题型与玩家难度需求。
- [SuguruPuzzles Kurotto online](https://www.sugurupuzzles.com/kurotto-puzzle-rules-solving-techniques.html) 公共在线交互、解法介绍。
## V0–V3
先写重复计数及唯一解测试（V0 模型未存在红灯）；Python固定种子生成（V1）；独立 JS 洪泛与4096以内穷举（实际每关512）（V2）；完成判定、标白、提示撤销、双宽真实逐关解题（V3）。
复验 python generate.py; node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
