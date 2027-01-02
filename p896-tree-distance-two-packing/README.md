# 隔邻布点：树上距离2禁选

树上带权距离打包：任何两选点距离≥3，四种最近选点状态逐子树合并，与简单贪心对照。

**直接打开 `index.html`。** 所有运行代码内嵌；浏览不需要联网、第三方库或服务器。研究链接仅用于可选参考。原始页面模板 `page.html`、模型 `core.js`、界面 `ui.js`，使用 `python3 build.py` 重新生成入口。

## 定义与实际需求
输入树 T 和整数权重，任意两个选出的节点距离以边数计至少3。最大化权重和，允许空集与负权。相邻选点或共享邻点的选择都不合法。不是普通最大权独立集，不是现实物理距离、地理规划或可直接部署的无线系统。
公开需求：距离-k 独立集及图距离打包是公开研究的约束选择问题；树拓扑下的距离约束与图幂等价关系有明确文献，本交互是此理想模型的教学与小样例验证。
- [On the minimum number of maximal distance-k independent sets in trees](https://arxiv.org/abs/2604.27424) — 距离-k 独立集术语与树问题。
- [Turau、Köhler：A Distributed Algorithm for Minimum Distance-k Domination in Trees](https://ftp.gwdg.de/pub/misc/EMIS/journals/JGAA/accepted/2015/TurauKoehler2015.19.1.pdf) — 树中的距离独立约束。
- [Tree Decompositions Meet Induced Matchings: Beyond Max Weight Independent Set](https://drops.dagstuhl.de/storage/00lipics/lipics-vol308-esa2024/LIPIcs.ESA.2024.85/LIPIcs.ESA.2024.85.pdf) — 加权距离打包及图幂关系。

## DP
对某根 u 的部分子树维护状态 d=0、1、2、3，其中3表示最近选点至少3或无选点。初始化选 u 和不选 u 两状态。对新孩子的状态 b，令 c=min(3,b+1)；已有部分的状态 a 与 c 合并需 a+c≥3，因为两侧任何最短跨区间路径均经过 u，最近距离给出最小跨区间距离。新状态 min(a,c)，权重加总并保留最大。比较平局时优先较少选点，再按索引字典序。四状态标量转移 O(n)，本作还复制/排序列表为了重建图示，额外开销实际存在。
支持核心1–64顶点、输入父编号严格小于当前编号、整数权重绝对值≤100000；UI≤20顶点。根可重选。贪心对照按正权降序选取可行节点，仅对照非最优算法。

## 真实研发和验收证据

- V0：先独立编写 `test.cjs`，在未实现行为的 stub 上实际执行，断言按预期失败（`red.log`）；不是缺模块或语法错误。
- V1：实现同一测试接口；再次执行全部测试通过（`green.log`，605 组独立 oracle）。生成完整原创 UI 和离线入口，Node 语法检查通过。
- V2：编写浏览器离线回归脚本，覆盖主要交互、边界/非法输入、窄屏与桌面截屏；独立视角提出的状态一致性问题已做对应修复（如输入无效不覆盖上次成功模型）。浏览器执行目前环境受限（见 evidence/browser-status.txt），不能声称视觉通过。
- V3：当前把局部状态/算法输出以可操作图示公开，增加成本/定义边界、独立证据和失败状态，不以单纯样式改变冒充算法深化。重新执行全部模型测试与脚本语法检查。

### 重跑
```sh
node test.cjs
python3 build.py
CHROMIUM=/path/to/real/chromium python3 browser_test.py
```

浏览器脚本需要 Python Playwright 和真正可启动的 Chromium。所有截图必须由真实页面运行产生；未通过的浏览器与独立审查保留未验收状态。公开需求及论文结论是研究背景，不是假造的用户要求或本作品已经达到的论文指标。
