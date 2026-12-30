# 两端夺币
Clemson（原MIT课程练习）、UTK和UC Irvine的算法教学均讨论两端取币博弈的区间动态规划。这里是无金钱的理论博弈，用户可挑战最优后手，或显示双方最优逐步见证。1–40枚0–1000000整数；输入顺序固定，完全信息、双方轮流取一端直到空，固定总和。当前玩家最大净差 DP[l,r] = max(左值−对手剩余最优差, 右值−对手剩余最优差)，平局左取。O(n²)，每次后手依照当前剩余区间求最优，用户可以偏离。不是贪心拿大币，也不是兑换硬币或现实赌局。
## 迭代
V0 写独立无记忆化整棵博弈树最小最大枚举，缺模型失败；V1 600种子队列n1–12，DP净差与绝对先手/后手收益 minimax 一致，双最优演示逐币守恒；V2 可编队列、对局和记录；V3 实际离线1440/320，单币、40最大值、无效、清旧数据、截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://people.computing.clemson.edu/~bcdean/dp_practice/ — 动态规划练习与取币规则。
- https://web.eecs.utk.edu/~leparker/Courses/CS581-spring14/Lectures/6-Jan-28-Dyn-Pgmg-LCS.pdf — 区间最优策略课堂。
- https://ics.uci.edu/~goodrich/teach/cs161/notes/dynamic — 双方最优与贪心误判的教学。
