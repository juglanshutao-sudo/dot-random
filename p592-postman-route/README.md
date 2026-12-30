# 街巷闭环巡检
Edmonds–Johnson原始研究、MIT城市运筹教材及WPI匹配讲义均讨论无向加权邮差回路（遍历每条边至少一次并回到起点）。本工具为抽象数学模型，2–8节点、1–14条正整数权值1–1000的无向简单连通图，固定0起点。Floyd求全对最短路，奇度点子集DP求最小配对，复制每对点最短路，构建所有点偶度的多重图后Hierholzer构造欧拉闭环。正权条件下最优新增边可取0/1次数，因为额外重复两次不影响度奇偶性，删掉后原图仍连通；独立枚举所有边子集，令其度奇偶恰为原图奇点，验证最优新增成本及实际闭环覆盖。不同于TSP仅访问点、欧拉路径只走原边；非实际交通路况。
## 迭代
V0 独立边子集奇偶枚举和完整路线覆盖、权值、闭合断言先写，缺模型真实失败；V1 210个种子连通图n2–8及树、无连通、非法权边界；V2 图、最优配对路径、重复边和全闭环序列；V3 真实离线1440/320，已知样例、树、无解、最大节点、输入清旧及截图。node test.cjs; node build.cjs; CHROME_BIN=实际Chrome python browser_test.py。
## 核实参照
- https://web.eecs.umich.edu/~pettie/matching/Edmonds-Johnson-chinese-postman.pdf — 原始研究与奇偶约束。
- https://www.mit.edu/course/other/urban_or_book/www/book/chapter6/6.4.4.html — 无向邮差最短配对法。
- https://users.wpi.edu/~martin/TEACHING/3233/MA3233LectureNotes.pdf — 匹配与路径覆盖最优性教学。
