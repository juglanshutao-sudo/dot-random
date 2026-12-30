# 最小覆盖窗

需求证据：LeetCode #76 明确需要重复字符的最短覆盖；ETH Zurich 滑动窗口课堂练习展示最短覆盖基本机制；NeetCode 自有教学资料强调重复次数与缩窗。本原创离线入口显示每一个加入、候选、移出操作及当前/最终窗口。

核实参考：
- [LeetCode Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
- [ETH Zürich In-Class Exercises Sliding Window](https://lec.inf.ethz.ch/baug/informatik2/2019/slides/exercise6.pdf)
- [NeetCode Minimum Window Substring](https://neetcode.io/problems/minimum-window-with-characters/solution)

打开 index.html，文本0–1024码点、目标0–128码点，匹配严格 Unicode 码点（不做字素聚合、大小写折叠或规范化）。目标多重集有总缺失量：添加一个尚未达到所需数量的字符减少缺失；覆盖时记候选并缩左端，移除使数量不足的字符增加缺失。半开区间[l,r)；等长保留较早起点。空目标最优为空窗[0,0)，无覆盖为无解区别于此。独立按每个起点枚举首个有效终点检查最优。当前窗口图与最终绿框标示，所有输入文字安全以 textContent 显示。

V0先写测试红；V1真实1040种随机 Unicode 文本/目标，独立按长度与位置枚举并逐个消耗多重集检验，另边界与等长核验；V2单HTML操作与旧输出清除；V3双宽真实离线浏览器。
