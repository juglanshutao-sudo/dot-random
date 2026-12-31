# P800 二维 Fenwick 矩形和

点增加与二维闭区间查询，展开四个前缀和容斥。直接双击 index.html，全离线，无依赖。

## 范围及需求
二维 Fenwick 每个槽 (i,j) 表示 lowbit(i)×lowbit(j) 的前缀角邻接矩形，对两维分别推进/后退。点增加和前缀查询 O(log n log m)，四前缀容斥得到任意矩形和。操作先完整验证再执行，不混用 0 基 UI 与1基树槽。独立逐格求和核验每次查询，并检查每个树槽覆盖。

## 参照（已于 2026-12-31 通过网页检索核对对应主题）
- https://www.cses.fi/problemset/task/1739 —— 森林二维点更新矩形查询公开题
- https://usaco.guide/plat/2DRQ —— 二维 Fenwick 的双循环
- https://cp-algorithms.com/data_structures/fenwick.html —— Fenwick 前缀与多维更新

## V0–V3
- V0：构造错误朴素基线的反例，test.cjs 先运行反例并验证故障成立。
- V1：model.js 单独提供确定性计算。
- V2：固定样本、错误输入和独立穷举/模拟，对照每个结果；node test.cjs。
- V3：交互、视觉说明、独立页面打包。node build.cjs；CHROME_BIN=... python browser_test.py 验证离线桌面与 320px。

默认例：初始全和45，中心+10后右下四格和38，左上两格和3

作者自验不能代替独立评审。
