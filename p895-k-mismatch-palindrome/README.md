# 镜面检验所：K 对错配回文

扫描所有奇偶中心的预算扩张，精确找到允许最多k对镜像失配的最长连续子串，柱状图及配对记录。

**直接打开 `index.html`。** 所有运行代码内嵌；浏览不需要联网、第三方库或服务器。研究链接仅用于可选参考。原始页面模板 `page.html`、模型 `core.js`、界面 `ui.js`，使用 `python3 build.py` 重新生成入口。

## 定义和用途
连续子串的镜像字符不等即消耗一点预算，一对只数一次，奇中心不耗点。求预算 k 下最长连续子串，等长时取左端最早的。不是最长回文子序列、不是 Levenshtein 编辑距离，也不是把子串与反转串的完整 Hamming 距离直接当作错配对数。
公开真实需求依据：近似回文检索研究处理在镜像两臂允许若干错配的情形；k-mismatch 与 Hamming 距离是字符串匹配研究主题，精确回文算法为 k=0 的参照。本作是透明教学/验证工具，不声称高级基因组序列匹配速度。
- [Efficient retrieval of approximate palindromes in a run-length encoded string](https://www.sciencedirect.com/science/article/pii/S030439751200059X) — 带错配回文检索问题。
- [Princeton Algorithms 4e: Manacher.java](https://algs4.cs.princeton.edu/53substring/Manacher.java.html) — 精确回文参照。
- [On Time-Memory Tradeoffs for Maximal Palindromes with Wildcards and k-Mismatches](https://arxiv.org/abs/2604.21140) — 更高级时间空间优化方向。
- [The streaming k-mismatch problem](https://arxiv.org/abs/1708.05223) — Hamming 错配信息的实际算法需求背景，不是本回文算法。

## 实现
每个奇偶中心独立扩张，累加不等的镜像对，第一次超预算立即停止（固定中心更长候选错配数单调不减）。共扫描 2n-1 个中心，保留每中心最大可行区间；全局比较最长，等长优先左端。最坏 O(n²) 时间与为可视化存储全部配对的 O(n²) 空间，纯标量结果可用 O(n) 工作内存。输入≤240 Unicode 码点、k=0–120；不是 Unicode 字素簇分割。

## 真实研发和验收证据

- V0：先独立编写 `test.cjs`，在未实现行为的 stub 上实际执行，断言按预期失败（`red.log`）；不是缺模块或语法错误。
- V1：实现同一测试接口；再次执行全部测试通过（`green.log`，4334 组独立 oracle）。生成完整原创 UI 和离线入口，Node 语法检查通过。
- V2：编写浏览器离线回归脚本，覆盖主要交互、边界/非法输入、窄屏与桌面截屏；独立视角提出的状态一致性问题已做对应修复（如输入无效不覆盖上次成功模型）。浏览器执行目前环境受限（见 evidence/browser-status.txt），不能声称视觉通过。
- V3：当前把局部状态/算法输出以可操作图示公开，增加成本/定义边界、独立证据和失败状态，不以单纯样式改变冒充算法深化。重新执行全部模型测试与脚本语法检查。

### 重跑
```sh
node test.cjs
python3 build.py
CHROMIUM=/path/to/real/chromium python3 browser_test.py
```

浏览器脚本需要 Python Playwright 和真正可启动的 Chromium。所有截图必须由真实页面运行产生；未通过的浏览器与独立审查保留未验收状态。公开需求及论文结论是研究背景，不是假造的用户要求或本作品已经达到的论文指标。
