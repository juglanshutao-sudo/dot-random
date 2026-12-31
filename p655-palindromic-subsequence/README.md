# 最长回文子序列
课堂需求：Loyola Comp363明确要求动态规划与恢复见证；此工具展示区间和选中位置，区别P544最少回文分割。
- https://anh.cs.luc.edu/363/notes/09dynProg.html 课堂回文子序列题和恢复。
- https://ksvi.mff.cuni.cz/~dingle/2023-4/prog_2/notes_9.html 二维DP与见证。
- https://pure.au.dk/portal/en/publications/on-finding-longest-palindromic-subsequences-using-longest-common-/ ESA2024作者机构页面，LCS回溯陷阱，采用直接区间DP避免混淆。
按Unicode码点、原样比较，不归一化；最多60，不等同字素簇。相同端点保留，其他情况跳过产生最大值的一端。并列优先跳左。
V0独立子序列枚举先行，缺模块红；V1 450个0–14码点确定性样本逐个穷举全部子序列，对照最优长度、严格递增下标及回文性；V2回溯着色、码点见证；V3实际双宽离线，空/emoji/最大长度/错误及陈旧状态。
复现：node test.cjs；node build.cjs；CHROME_BIN=<chromium> python browser_test.py。
