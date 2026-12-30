# 双序列切口
Princeton教材练习与Illinois CS374 lab提出两排序数组求联合中位数，LeetCode正式题源明确是不含排序开销的对数搜索需求。工具接收两个非降序数组（各0–100个绝对值≤10亿整数，至少一个非空），二分短数组切口，长数组切口由左侧总大小确定，使用边外±∞；奇数取左最大，偶数平均左右端。数值安全精确含半整数。展示完整合并另计，输入校验也不是核心对数复杂度。切口搜索O(log(min(m,n)+1))，独立简单合并及排序验证，非流式双堆中位数。
## 迭代
V0 独立拼接排序和切口不变量断言先写，缺模型失败；V1 960组合不同长度0–30、重复/负数和边界，全部一致；V2 两数组切口、二分尝试、比较次数和合并；V3 实际离线1440/320，奇偶、空、重复、极值、无效非排序输入、清旧结果和截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://introcs.cs.princeton.edu/java/42sort/index.php — 两排序数组中位数对数时间练习。
- https://courses.grainger.illinois.edu/cs374al1/sp2026/solutions/lab6a-sol.pdf — 二分搜索课程。
- https://leetcode.com/problems/median-of-two-sorted-arrays/?show=1 — 正式题源（长度不同/空数组）。
