# P75 句读分栏
中文横排有限禁则模拟，而非实际排版引擎。1–80 格，最多10000 UTF-16代码单元；Intl.Segmenter 依字素，ASCII可打印起始字素半格，其他一格（不是真实字体宽度，也不实现完整东亚宽度规则）。保留每个LF/CRLF逻辑段落，不修改内容；不支持制表、控制字符。禁则包括常见中西文闭合标点、点号禁行首，开括号和开引号禁行尾，连续两个……/——软断处罚。不挤压标点、不完整实现Unicode规则、不西文断词。朴素贪心填满，与DP在允许宽度内最小化(违反数、行数、非末行空余平方和)形成可比较解；硬换行和不可满足禁则明确标红。同一段原始字符全部保留。TXT 导出加入软断换行（CRLF标准化LF）。
## 需求核实及参照
- [W3C 中文排版需求 CLReq](https://www.w3.org/TR/clreq/)：中文出版物在行间位置约束和先挤后推；本作仅模拟固定格宽推出/优化，不冒充完整CLReq。
- [UAX #14 Line Breaking](https://www.unicode.org/reports/tr14/)：断行机会与语言定制；本项目是明确教学子集。
- [CSS Text Module Level 3](https://www.w3.org/TR/css-text-3/)：line-break 分严格程度，关注符号附近换行；本作独立算法可显示违反数。
## V0–V3
V0 先写禁则、硬断、宽度及输入测试；V1 朴素+动态规划与独立审计；V2 并列比较、问题标注、TXT与失效状态；V3 真实 Chromium 断行/不可解/导出/窄屏/离线与截图。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
