# 交换也算一步
研究需求：字符串纠错/拼写距离需允许相邻交换，R Journal明确区分OSA与真DL，P142普通编辑距离没有交换。
- https://oamonitor.ireland.openaire.eu/rpo/rcsi/search/publication?pid=10.1145%2F321879.321880 Lowrance–Wagner原始论文。
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6551241/ 后续研究、单位成本算法。
- https://journal.r-project.org/articles/RJ-2014-011/index.html OSA与DL定义区别。
0–60 Unicode码点，区分空白与大小写，不归一化。插删替换及相邻交换成本1。DL记录先前字符出现位置来考虑跨越的删+交换+插；OSA只考虑直接2×2相邻交换。显示两者前缀表，不提供编辑序列恢复。
V0先写独立操作图BFS oracle，缺模块红；V1对三字母表所有长度≤3共40串的1600有序串对，BFS至深3（任意两串可用替换与插删在3次内相互转换），准确核对真DL；同时验证OSA对称且不低于DL，并显式CA→ABC反例；V2两表差异着色；V3真实双宽离线及输入改动、上界、Unicode和空串测试。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
