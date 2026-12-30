# 间隙有代价
MIT、CMU、Toronto的序列对齐讲义讨论仿射开隙与延长代价；用于算法教育、复核符号序列全局对齐。本工具两条0–40个大写英文字母，四个0–20整数参数；匹配得m、错配扣mm、同方向连续长度k间隙扣o+(k−1)e。允许换方向的相邻间隙，按新的间隙开始计（明确区别于禁止直接X↔Y的变体）。M末列双字符，X末列B空隙，Y末列A空隙，转移保留三状态最大分数并回溯；此实现初始M[0,0]=0，终点任何状态，计入首尾间隙。相同分数按状态索引确定，返回一个最优。数学模型不作生物学推断或诊断。
## 迭代
V0 先写独立递归枚举每种合法对齐列、结尾逐列按间隙方向打分，缺模型失败；V1 432组合n,m0–5、12组随机符号及参数，最优和见证、间隙连贯计分与空序列核验；V2 三状态矩阵及回溯图；V3 真实离线1440/320，连续间隙手算、空串、最大长度、非法字母、修改清除、截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://courses.csail.mit.edu/18.417/fall01/lecture-03.pdf — 仿射间隙DP多矩阵。
- https://www.cs.cmu.edu/~durand/03-711/2004/Lectures/lecture091404.html — o+(k−1)e记分规则与全局对齐。
- https://www.cs.toronto.edu/~brudno/csc2427/Lec8Notes.pdf — 状态区分与平方时间递推。
