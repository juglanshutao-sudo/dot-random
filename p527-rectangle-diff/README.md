# 矩形加值印记

需求证据：Imos 方法原始讲解扩展多维前缀差分；AtCoder 0007 官方解析明确将矩形批量加值压缩为四角（含哨兵）；AtCoder 0070 的 XOR 版本展示相同边界框架在另一运算中的需求。本原创工具仅实现整数加值，不把 XOR 当加法。

核实参考：
- [The imos method](https://imoz.jp/algorithms/imos_method.en.html)
- [AtCoder 0007 editorial, 2D imos](https://atcoder.jp/contests/awc0007/editorial/15985?lang=en)
- [AtCoder 0070 editorial, standard and XOR imos](https://atcoder.jp/contests/awc0070/editorial/19434)

打开 index.html：1–20行列，底值与增量±1000000整数，0–100条矩形，1基闭区间且按行/列从小到大，端点在原网格内。以零差分记录每个矩形四角(+ − − +)，R+1 × C+1 哨兵避免边界特判；横前缀再纵前缀得到累计增量，裁掉哨兵并加底值。另一条实际逐格朴素路径逐个应用操作，完整矩阵相等才显示成功。四角与朴素写入实数计数，不混同恢复成本及运行时间。本工具面向批量离线增量，不是矩形求和查询或任意在线更新。

V0测试先行红；V1实际720随机矩形批次由每格独立覆盖条件求和、朴素/四角计数核对，20×20 100次边界与无效矩形；V2单HTML可查看各重建阶段和角点；V3双宽实际离线浏览器。
