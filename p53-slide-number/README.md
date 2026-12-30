# 序列车站 P53
离线打开 index.html，3×3/4×4/5×5，合法随机打乱、触控、方向键控制空格、撤销、可解性检查、导入自定义盘。仅3×3使用BFS最短提示；4/5阶生成盘提示已知可达路径（非最短），走错时先回退，再沿打乱逆路径走向完成；自定义大盘无求解提示。打乱步数12/28/54不保证实际最短距离。
## V0–V3
V0 核心规则、奇偶检验、固定种子逆路径；Node实际打印三尺寸合法盘、逆序与回放成功。V1 通过150个不同种子、奇偶互换及3阶一移动测试。V2 加入自定义盘验算、三种屏幕难度和提示，移动计步/撤销。V3 补测试逐步使用 4/5 阶提示更新可达路径（原本只有一次回退提示），独立HTML与Chromium真实三盘全程、不可解拒绝、导入和390px回归。
## 核实依据
- [Princeton COS226 slider puzzle](https://www.cs.princeton.edu/courses/archive/spring19/cos226/assignments/8puzzle/specification.php) 明列可解性逆序规则、曼哈顿启发式与作业需求。
- [Simon Tatham Fifteen](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/fifteen.html) 相邻滑块规则、光标交互。
- [Princeton Algorithms BFS](https://algs4.cs.princeton.edu/41graph/) 无权状态图最短路。3阶至多181440可达状态，极难自定义盘求解短暂阻塞主线程。
需求证据为实际课程作业中的判断可解性及求解，并非声称有人委托开发。
复现：python build.py；node --test test.cjs；CHROME_BIN=/workspace/shared/dot-random-browser/chromium python browser_test.py。作者自测。
