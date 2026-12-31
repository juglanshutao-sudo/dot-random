# P878 最短公共超串重建

字符串必须成为连续子串：重叠图、子集DP及拼接路径。直接双击 index.html，全离线，无依赖。

## 范围及需求
与 P783 最短公共超序列区别在连续包含。先去掉被包含和相同串，剩余的最短超串可按首次出现顺序排列并由最大后缀/前缀重叠构造；DP(mask,last)保留最短长度及前驱。O(n²2ⁿ)状态转移，限制12。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/find-the-shortest-superstring/ —— 公开连续子串最短超串任务
- https://math.mit.edu/~goemans/18434S06/superstring-lele.pdf —— 重叠和贪心近似边界
- https://www3.cs.stonybrook.edu/~skiena/549/lectures/preliminaries/ —— 超串NP难与路径联系

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：五串示例

作者自验不能代替独立评审。
