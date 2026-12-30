# 白域菱裁
双击 index.html，原创四关3×3 Shakashaka（Proof of Quilt）。每非数字格可整白，或黑色直角三角形占半格（四种朝向），数字格保持黑。数字表示正交邻接的三角格数；所有共享边连通白域为矩形（含旋转45°矩形）；两白域可在点相触。选工具、点击涂色，逐格提示、撤销和重开；待定格必须全部标明。
## 独立唯一性
固定种子501选3个黑格，对于其余6格完整枚举5^6=15625种配置。把格子划为四个面积1（坐标放大2倍）的原子三角；Python共享边洪泛白域，每域面积等于轴对齐包围矩形或45°旋转包围矩形，是充要条件（域为其闭包矩形内有限原子并集）。按数字邻接签名选唯一解，四关均非平凡有至少两三角。另以 JS 原子边对消、并查集合并共享边、边界闭环且化简后恰四正交角独立判矩形，完整枚举四关验证均唯一。
## 核实参考与真实需求
- [Nikoli Shakashaka 官方规则](https://www.nikoli.co.jp/en/puzzles/shakashaka/) 直角半三角和矩形白域。
- [Puzzle-Shakashaka rules](https://www.puzzle-shakashaka.com/shakashaka-rules.html) 现有交互式解题学习需求。
- [Cross+A Shakashaka](https://www.cross-plus-a.com/html/cros7shak.htm) 四朝向、矩形约束与计算机求解。
- [Xavier Badin de Montjoye Shakashaka rules](https://xavierbdm.fr/en/en-shakashaka-rules/) 五种格状态与交互形状工具需求。
## V0–V3
V0 先写唯一性与单三角反例测试，无模型失败；V1 Python原子域矩形包围面积、生成四关；V2 独立JS边界判矩形枚举全部；V3 双宽浏览器完成四关、单格提示撤销重开实际检查。复验 python generate.py; node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
