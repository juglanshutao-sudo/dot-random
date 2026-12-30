# P300 空值逻辑显微镜
0、1、NULL布尔有限语义，AND OR NOT = <> IS NULL IS NOT NULL，WHERE仅TRUE保留。非任意SQL执行器，无实际连接；显示内置表达式与真值表。真实SQLite仅离线独立Python oracle 内存库/固定查询/参数合成值，63表达式与63筛选。没有类型转换或连接语义。
## 核实需求和参照
- [SQLite SQL Language Expressions](https://www.sqlite.org/lang_expr.html)：NULL算子和例外。
- [PostgreSQL Logical Operators](https://www.postgresql.org/docs/13/functions-logical.html)：三值真值表，布尔学习。
- [SQLite SELECT](https://sqlite.org/lang_select.html)：WHERE过滤语义是真实查询需求。
## V0–V3
V0失败先验；V1真值运算和严格输入；V2实时表达式与过滤；V3实际SQLite全组合、Chrome真实操作和双宽。复现 node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
