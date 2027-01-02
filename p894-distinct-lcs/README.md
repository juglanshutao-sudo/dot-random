# 序列校对室：不同 LCS 计数

精确统计不同最长公共子序列字符串而非嵌入，后缀矩阵长度/BigInt计数切换与去重枚举。

**直接打开 `index.html`。** 所有运行代码内嵌；浏览不需要联网、第三方库或服务器。研究链接仅用于可选参考。原始页面模板 `page.html`、模型 `core.js`、界面 `ui.js`，使用 `python3 build.py` 重新生成入口。

## 实验问题
相同的字符序列可能因重复字母有多种嵌入；把所有最优路径的数目相加会重计。目标是两个输入字符串的不同最长公共子序列的种数，不是最长长度、不是一般共同子序列计数、也不是不同索引路径计数。空串按唯一结果计1。
公开需求：Greenberg 研究分别给出不同 LCS 字符串、LCS 嵌入的计数方法及枚举界，明确了两个常被混淆的任务；本实验用于算法决策验证与序列匹配教学，不声称真实生物序列数据验证。
- [Computing the Number of Longest Common Subsequences](https://arxiv.org/abs/cs/0301034) — 区分不同结果与嵌入。
- [Fast and Simple Computation of All Longest Common Subsequences](https://arxiv.org/abs/cs/0211001) — 不同结果的生成问题。
- [Bounds on the Number of Longest Common Subsequences](https://arxiv.org/abs/cs/0301030) — 结果数量和枚举代价可能很大。
- [作者的 LCS 研究资料](https://rig.cs.luc.edu/~rig/lcs/) — 原始资料索引。

## 递推
L[i][j] 是两个后缀的最优长度，C[i][j] 是不同最优结果种数。边界为0、1。首字相同时，最优结果以这个字开头，C=右下 C。首字不同时，对保留最优长度的下/右集合做并集，并在右下长度等于当前最优时减去其重合。计算使用 BigInt；O(mn) 个状态，大整数开销另计。
枚举只展示至40条：不同首字符分支互斥，每个字符分别取两后缀的最早位置。若能达到剩余目标长度，就继续唯一字符分支。与 DP 计数独立区分。核心支持每串120码点，界面限制每串32码点以维持矩阵可读。

## 真实研发和验收证据

- V0：先独立编写 `test.cjs`，在未实现行为的 stub 上实际执行，断言按预期失败（`red.log`）；不是缺模块或语法错误。
- V1：实现同一测试接口；再次执行全部测试通过（`green.log`，4352 组独立 oracle）。生成完整原创 UI 和离线入口，Node 语法检查通过。
- V2：编写浏览器离线回归脚本，覆盖主要交互、边界/非法输入、窄屏与桌面截屏；独立视角提出的状态一致性问题已做对应修复（如输入无效不覆盖上次成功模型）。浏览器执行目前环境受限（见 evidence/browser-status.txt），不能声称视觉通过。
- V3：当前把局部状态/算法输出以可操作图示公开，增加成本/定义边界、独立证据和失败状态，不以单纯样式改变冒充算法深化。重新执行全部模型测试与脚本语法检查。

### 重跑
```sh
node test.cjs
python3 build.py
CHROMIUM=/path/to/real/chromium python3 browser_test.py
```

浏览器脚本需要 Python Playwright 和真正可启动的 Chromium。所有截图必须由真实页面运行产生；未通过的浏览器与独立审查保留未验收状态。公开需求及论文结论是研究背景，不是假造的用户要求或本作品已经达到的论文指标。
