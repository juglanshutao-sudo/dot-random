# P799 类型括号最少补全

只插入括号、不删除、不改变原顺序，构造最短合法嵌套序列。直接双击 index.html，全离线，无依赖。

## 范围及需求
区间DP空串0、单字符需补配对1。长度≥2：若端点本身配对则候选内部DP；另外枚举任意非空前后区间拆分，选择最少插入。重建明确标注原有及新增字符，校验括号类型与嵌套、原序列子序列以及输出长度。独立枚举所有合法三类型括号序列至原串长度的配对数（最坏每个原字符补一个）验证短输入最优性。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://onlinejudge.org/external/16/1626.pdf —— 公开最短合法括号超序列原题
- https://cp-algorithms.com/combinatorics/bracket_sequences.html —— 多类型合法括号定义与生成
- https://web.stanford.edu/class/cs106b-8/assignments/assign3/balanced —— 三种括号嵌套合法性教学需求

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：([)]{ → 最少3次插入

作者自验不能代替独立评审。
