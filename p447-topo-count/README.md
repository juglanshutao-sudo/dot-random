# 拓扑序账簿

需求证据：AtCoder ABC041 D 提出在部分排名约束下计数合法全序；Brightwell/Winkler 讨论精确线性扩展计数难度。本原创交互工具针对1–18节点，允许查看全部计数及指定字典序见证，不是比赛答案复刻。

核实参考：
- [AtCoder ABC041 题目集合](https://atcoder.jp/contests/abc041/tasks_print?lang=en)，D 项为计数题。
- [Brightwell, Winkler, Counting Linear Extensions](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/BrightwellGraham/brightwelllinext.pdf)，1991 研究论文。
- [AtCoder AGC002 官方解析](https://img.atcoder.jp/data/agc/002/editorial.pdf)，含拓扑排序数目动态规划的特例。

dp[S] 是放置集合 S 后的补全数量，dp[all]=1，枚举未放置且全部先决项已在 S 中的 v，求和 dp[S+v]。BigInt 精确；O(n·2^n) 计算与 O(2^n) 状态。若图有环则 dp[0]=0；自环亦然。重复边去重。局部统计转移包含不可达前缀的状态，不等于真实排列个数。字典序 rank 从 1 开始，按候选节点编号检查每个区间的精确大小；当选中区间后继续递归定位。不考虑工期、并行工作与资源。

V0先写断言保存红；V1真实枚举100个小图全部顺序检验精确计数和首/中/末序号，验证18!、链、环与无效输入。V2离线可交互依赖图与定位。V3真实双宽浏览器。

V0.1.1：作者联系表检查发现初始依赖图容器纵向滚动，完整节点不能同时看到；改为保持 SVG 宽高比并在窄屏缩放，重新真实运行测试。
