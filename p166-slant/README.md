# 斜线织径 P166
双击 index.html。Slant/Gokigen Naname四原创关，每格恰一斜线，数字顶点度满足且网络无闭环、不要求连通。随机顺序加入不成环的斜线构建题解，再移除顶点线索时逐次唯一验证。并查集检测闭环，度数剩余容量剪枝后穷举唯一。显示闭环边、冲突顶点、撤销与完整搜索提示。
## 核实参照
- [Debian Simon Tatham puzzle manual](https://sources.debian.org/src/sgt-puzzles/20250730.a7c7826-1/puzzles.but)：Slant规则及原作者归属。
- [MTA Adventures in Logic](https://mta.nstu.ca/images/mta/MTANewsletterMay2025.pdf)：真实数学教师教学逻辑推理活动，不复制题目。
- [Sorted Puzzles Gokigen Naname](https://sortedpuzzles.com/wp-content/uploads/2025/01/Gokigen-Naname_Puzzle_13.pdf)：顶点度及禁止闭环说明。
## 迭代
V0 图边、并查集/度数、生成唯一性及Node测试；V1 SVG网格及顶点；V2 方向/撤销/闭环和提示；V3 真实浏览四关逐格完成、闭环拒绝、1440/320离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
