# 格影档案 P37
本地双击 index.html，五个原创数织关卡，绿格/×/擦除、撤销、线索冲突检测、基于唯一完整解的逐格提示。手机支持显式工具，不依赖右键。每一关完整填色或留白后验收；切换关卡不保存草稿。
## 实现及迭代
- V0 core.js 建立枚举每行 2^n 位模式，按列候选逐行剪枝，最多枚举两解；node 实际首轮五个图形解数为 1,1,1,1,2。第五张原位串第三行 10100101 有多解。
- V1 第五张改第三行 10110101，五关重新验证唯一；采用原创图案、按钮网格和三态填格。
- V2 添加行列单独可行性检查、撤销及基于完整解的一格提示（冲突时拒绝提示），支持小屏幕。
- V3 合并源码为自包含HTML，Node 与真实 Chromium 操作五关完整验收、检查手机溢出；浏览器测试证据见 evidence/。作者自测，不冒充独立评审。
## 核实依据
- [Simon Tatham Pattern](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/pattern.html)：每行列线索表示连续格长度、交互的标记语义。
- [Nonograms: Combinatorial questions and algorithms](https://www.sciencedirect.com/science/article/pii/S0166218X14000080)：行候选一致性求解与块间距定义。
- [Nonny](https://github.com/gkikola/nonny)：开源设计明确提供唯一解检查；真实需求依据 [Nonogram Database](https://github.com/Sprunth/nonogram-db) 明说开源作品原创谜题数量不足且来源可疑，并要求唯一解。本项目没有取其关卡或代码。
## 复现
python build.py；node --test test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。搜索为小规模完整枚举，不宣称可扩展到大图；红线索只检测局部，与全局矛盾可能不同。
