# P831 最少插入构造回文

只插字符，求最短回文并高亮新增字符，核验原串完整保留。直接双击 index.html，全离线，无依赖。

## 范围及需求
区间 DP 空/单字符插入数0，等端点内部最优直接配对，否则在一端补镜像，取其中较少插入并保存来源标记。构造合法回文、原始码点作为子序列且长度=n+cost；独立穷举短串最长回文子序列，用最少插入数 n−LPS 交叉校验。只比较码点，用户文本以 HTML 转义和 textContent 显示。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/description/ —— 公开最少插入回文需求
- https://ximera.osu.edu/jathiel/MAT1630/MAT1630/Dynamic/Dynamic —— OSU课程最少插入回文递推
- https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/editorial/?envId=dynamic-programming&envType=study-plan-v2&id=dynamic-programming —— 官方独立 LPS 最少插入关系

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：mbadm 最少插入2次

作者自验不能代替独立评审。
