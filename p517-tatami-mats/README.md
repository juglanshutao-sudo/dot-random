# 畳形拼域
双击 index.html，原创4关4×4 Tatamibari，输入以每块符号为锚再点两对角格。+宽等高、−宽>高、│高>宽；每块恰一符号，全部格被无重叠矩形覆盖，内部任一格点不允许四块同时相遇。选择同一符号后可重新铺，撤销、移除、重开；提示清除错块并放置正确一块，所有变化可撤销。
## 唯一性
以固定种子517随机优先铺第一空格为左上角的矩形，约束4–7块且含三种符号；秉持四角检查；每矩形选一个原始符号位置，Python独立 top-left exact cover 重新枚举至唯一。JS对每个线索穷举包含它的所有矩形、逐线索覆盖并检查四角，无面积线索依赖；四关唯一。不同于按面积数提示的 Shikaku，符号只限制高宽关系。
## 核实参考和需求
- [Tatamibari is NP-complete, arXiv](https://arxiv.org/abs/2003.08331) 正式规则与计算复杂性。
- [Tatamibari daily tiling puzzle](https://tatamibari.com/rules) 交互铺块及三符号与四角规则，实际玩家需求。
- [Cross+A Tatamibari](https://www.cross-plus-a.com/html/cros7ttbr.htm) 计算机求解需求。
- [World Championship puzzle magazine 2025](https://www.wcpn.nl/wp-content/uploads/2025/06/WCPN-Puzzelmagazine-25-05.pdf#page=9) 实际谜题规则。
## V0–V3
V0 先写四角/形状/唯一性测试，模型不存在红灯；V1 Python实际随机铺矩形生成，独立 exact cover；V2 JS逐线索矩形覆盖完整求解四关；V3 双宽将每关逐块铺完并核对、提示撤销重开。初次 Chromium 已做逐关测试后在末尾提示环节出现 locator #hint 30s 超时，未改源码或脚本，原样再运行两宽全部通过（仅说明当时观察到超时，不推断原因）。复验 python generate.py; node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
