# 热点树实验
同一随机排列插入，成功查询后 Splay 旋转到根；查询失败时旋转最后节点。所有查询与独立集合一致，每次检验父指针、BST 有序性、重复节点及全集。比较计数是一访问节点一次，不包括插入和验证；旋转单独统计。
公开教学需求：MIT 高级算法与 Stanford CS166 专门讲解 splay 和局部性。
- 原论文：https://www.cs.cmu.edu/~sleator/papers/Self-Adjusting.htm
- MIT：https://courses.csail.mit.edu/6.854/21/Notes/n03-splay.html
- Stanford：https://web.stanford.edu/class/archive/cs/cs166/cs166.1266/lectures/13/
实验 3规模×3分布×12种子(108组)，每组200访问。复现 node experiment.cjs，gzip -dc evidence/experiment.json.gz | sha256sum 与 experiment.sha256 核对；包括真实每次访问输入与计数。非计时，不推断全分布优势；普通BST没有旋转。V0 先行失败（缺模块），V1 Node，V2 独立页面，V3 Chromium 实际操作日志及截图。

## 实测汇总（每分布36组×200访问）

|分布|BST比较|Splay比较|Splay旋转|Splay比较更多的组数|
|---|---:|---:|---:|---:|
|random|37393|38975|31775|25|
|hot|33503|18037|10837|0|
|sorted|37337|31553|24353|12|
