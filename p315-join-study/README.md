# P315 连接算法对照室
限定内存整数等值 INNER JOIN，重复键输出Cartesian积的原始行下标对，未匹配不输出。Hash fixed right build, Map.get和首次Map.set分开；sort–merge实际递归归并排序每个键比较，扫描每次键三路比较、相等组扩展每次键测试。两者不是等价CPU单位；未测墙钟。存储代理仅建表右引用/排序后两侧引用与桶数，不代表峰值/字节，不含输出和临时数组。
## 需求/核实参照
- [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)：实际查询计划需要区分hash、merge和sort。
- [PostgreSQL Planner](https://www.postgresql.org/docs/19/planner-optimizer.html)：等值连接的真实优化器选择。
- [DuckDB Range Joins](https://duckdb.org/2022/05/27/iejoin)：等值条件hash匹配及排序merge思路。
## 实验与V0–V3
V0红测试，V1算法计数及重复/空数据校验，V2交互图及完整数据导出，V3实际192组合实验和独立Python穷举多重集，浏览器操作。16 seeds × 3 n(16,64,128) ×4 types：uniform、skew key0高频、disjoint左右不重叠、unique左右逆序。每组同样数据，独立Python重新生成并核验全部输出对。原始 evidence/experiment.json、node experiment.cjs、python oracle.py。统计（不同计数单位，非速度）：
uniform groups 48 total output 10345 avg map gets 138.66666666666666 avg key comparisons sort+scan 879.8125
skew groups 48 total output 217012 avg map gets 138.66666666666666 avg key comparisons sort+scan 824.6875
disjoint groups 48 total output 0 avg map gets 138.66666666666666 avg key comparisons sort+scan 792.4583333333334
unique groups 48 total output 3328 avg map gets 138.66666666666666 avg key comparisons sort+scan 654
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
