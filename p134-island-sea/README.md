# 群岛水文图 P134
双击 index.html。Nurikabe原创四关，数字格固定，陆岛各自正交连通且有且仅有一个数字并符合面积；海正交连成一个非空区域且无2×2。随机掩膜筛选合法地图后选择岛数字位置；枚举每数字的连通候选岛集合及互不接触组合，完整验证唯一。可选海/陆/未定，撤销，检查全局提示。证据非猜测游戏结果。
## 参照
- [Nurikabe rules booklet AZTest](https://aztest.org/static/main/logic/booklets/nurikabe-sample-booklet.pdf)：岛面积、海连通、2×2规则。
- [Puzzler Nurikabe guide](https://www.puzzler.com/puzzles-a-z/nurikabe)：规则及相邻数字间海等推理。
- [Hare publishing guide](https://www.harepublishing.com/how-to-nurikabe-puzzles)：正交连通及岛完成后的海。
## 迭代
V0 连通分组、候选岛、搜索生成与Node检验；V1 地图和模式；V2 暂定/擦除、撤销、禁区与全局提示；V3 真实浏览四关全部完成，错误标记无解及撤销、双屏离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
