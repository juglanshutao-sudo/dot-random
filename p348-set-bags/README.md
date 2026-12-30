# P348 多重集差分台
限定单列整数/NULL，PostgreSQL DISTINCT和ALL重复计数语义。NULL组相同而非普通SQL等号真。教学排序而非SQL顺序保证。独立SQLite真实UNION/INTERSECT/EXCEPT，ALL用ROW_NUMBER按值赋occurrence标签后做set运算（非SQLite原生INTERSECT ALL）；验证两模型多重集。无任意SQL与真实数据操作。
## 需求与核实来源
- [PostgreSQL Combining Queries](https://www.postgresql.org/docs/current/queries-union.html)：真实查询集合运算。
- [PostgreSQL SELECT](https://www.postgresql.org/docs/current/sql-select.html)：ALL min/max计数。
- [DuckDB Set Operations](https://duckdb.org/docs/current/sql/query_syntax/setops)：bag与set语义差异。
## V0–V3
V0红测，V1有限解析及六操作，V2逐值/输出对照，V3真实SQLite独立67数据集及Chrome最大400行输出双宽。node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
