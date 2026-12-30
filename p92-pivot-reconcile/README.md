# P92 交叉账格
有限TSV分组和交叉核对（3列，第一行独立列名，后续为行键/列键/数值；不支持带引号的TAB嵌套列）。两类键均去首尾空白，空键为null且不同于真实文字，分类保留首次出现顺序。可选择保留缺失分组或排除行；数值空白可剔除有效数或按0计数但仍记录缺失。非法数值不悄悄转零；普通十进制最多12位整数、4位小数，BigInt定点精确求和。最大2000行，1600交叉格。各单元记录有效数、行数、缺失和总额；无有效值显示—。单独从输入逐行算总计，再比对行小计和列小计的全部四型统计。CSV长表含scope与JSON键区别缺失，负数安全数字不加前缀，文本防公式注入。不修改真实表格。
## 公开需求与核实
- [pandas Group by](https://pandas.pydata.org/docs/user_guide/groupby.html) split-apply-combine 与明确缺失分组策略。
- [pandas pivot_table](https://pandas.pydata.org/docs/reference/api/pandas.pivot_table.html) margins 部分合计，dropna区别。
- [pandas reshape table layout](https://pandas.pydata.org/docs/getting_started/intro_tutorials/07_reshape_table_layout.html) 同一指标可借交叉汇总和groupby核对。
## V0–V3
V0 先写精确十进制/缺失/非法测试；V1 整数聚合和独立行列核对；V2 双策略、区分0/无值、长表导出；V3 Chromium真实操作及Python Decimal从导出表独立合计、错误和手机离线验证。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
