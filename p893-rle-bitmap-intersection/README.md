# 位流交界：区间 RLE 与位图 AND

交互编辑二进制位图，对照1区间端点扫描与32位字 AND；真实操作数、表示载荷和逐位输出，探索适用区间。

**直接打开 `index.html`。** 所有运行代码内嵌；浏览不需要联网、第三方库或服务器。研究链接仅用于可选参考。原始页面模板 `page.html`、模型 `core.js`、界面 `ui.js`，使用 `python3 build.py` 重新生成入口。

## 实验问题
数据库位图索引上进行 AND 时，在压缩载荷上直接运算能否减少扫描？这里把 1 的连续段表示为半开区间 [l,r)，端点各按 uint32 计；对照每 32 位一个原始 Uint32Array 字的 AND。并非 WAH 或 Roaring 实现。既不估算 JS 对象/数组实际内存，也不把区间比较与 AND 个数硬换成时间。输出载荷与两输入载荷分开计，长度及编码头忽略。
公开现实需求：Lawrence Berkeley 国家实验室 FastBit 研究针对大型科学数据的索引查询，开发字对齐压缩用于直算逻辑操作。Roaring 格式存在 run 与 bitset 容器，也规定了 run 过多时转换类型，说明分布会改变合适的编码。这些是公开的需求依据，不是用户调研或性能认证。
- [Wu、Otoo、Shoshani：An Efficient Compression Scheme for Bitmap Indices](https://sdm.lbl.gov/~kewu/ps/LBNL-49626.html) — 压缩位图查询成本和 WAH 背景。
- [Chambi 等：Better bitmap performance with Roaring bitmaps](https://arxiv.org/abs/1402.6407) — 区间/布局选择和真实用途背景。
- [Roaring Bitmap Format Specification](https://roaringbitmap.github.io/RoaringFormatSpec/) — 端点长度、容器表示和稠密阈值；本实验不冒充该格式。
- [Berkeley Lab FastBit 项目报道](https://cs-newsarchive.lbl.gov/news/2008/fastbit-digging-through-databases-faster/) — 科学数据分析用途背景。

## 机制
先把输入 A、B 各自扫描为最大连续 1 区间；两指针取 [max(lA,lB),min(rA,rB))，有正长度才产生结果；结束较早者前进，结束相同则双进。两个独立 Uint32Array 打包后逐字 AND，最后逐位解出。时间 O(rA+rB) 是压缩态交集扫描（不含编码解码）；原始位图 AND 是 O(ceil(n/32)) 字操作。界面展示本次真正执行的端点比较次数和 AND 字数。二者原语不同，绝非 CPU benchmark。n 不超过4096，可调整输入、区间步进和观察窗口。

## 实验

[实际30组扫描和载荷数据](EXPERIMENT.md)，含固定50%密度、改变区间长度的控制变量实验。

## 真实研发和验收证据

- V0：先独立编写 `test.cjs`，在未实现行为的 stub 上实际执行，断言按预期失败（`red.log`）；不是缺模块或语法错误。
- V1：实现同一测试接口；再次执行全部测试通过（`green.log`，1619 组独立 oracle）。生成完整原创 UI 和离线入口，Node 语法检查通过。
- V2：编写浏览器离线回归脚本，覆盖主要交互、边界/非法输入、窄屏与桌面截屏；独立视角提出的状态一致性问题已做对应修复（如输入无效不覆盖上次成功模型）。浏览器执行目前环境受限（见 evidence/browser-status.txt），不能声称视觉通过。
- V3：当前把局部状态/算法输出以可操作图示公开，增加成本/定义边界、独立证据和失败状态，不以单纯样式改变冒充算法深化。重新执行全部模型测试与脚本语法检查。

### 重跑
```sh
node test.cjs
python3 build.py
CHROMIUM=/path/to/real/chromium python3 browser_test.py
```

浏览器脚本需要 Python Playwright 和真正可启动的 Chromium。所有截图必须由真实页面运行产生；未通过的浏览器与独立审查保留未验收状态。公开需求及论文结论是研究背景，不是假造的用户要求或本作品已经达到的论文指标。
