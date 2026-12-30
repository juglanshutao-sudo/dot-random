# P47 索引页工坊
本地双击 index.html。选择阶数 3–7、显式新建，再加载整数序列逐项插入，观察真实页分裂。重复键不改变结构；内部页键为右子树最小值，叶页独有整数键，next 指针随插入分裂维护。点查到叶，范围定位下界后沿真实链表读取；自动审计每个节点占用率、内部子数、分隔键、排序、叶深、叶链、全局计数。可撤回上一插入（重放序列，不是删除算法）。UI 80 个唯一键，模型500键，键域 -9999..9999。

## 公开需求与参照，2026-12-30 核实
- [Microsoft SQL Server 索引架构](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-index-design-guide?view=azuresqldb-current)：B+ 树用根/中间/叶页加快检索；是工程需求证据。
- [PostgreSQL B-Tree Implementation](https://www.postgresql.org/docs/14/btree-implementation.html)：插入页不能容纳元组导致页分裂，新增子页指针故可向上传播。
- [SQLite 文件格式](https://www.sqlite.org/fileformat2.html)：表 B-tree 的数据位于叶、内部页组织键和指针；数据库实际结构复杂。本作不复刻任一数据库格式，无删除、页低水位回收、事务、MVCC、磁盘 I/O 或并发。

## V0–V3 实际演进
V0：先写跨阶数有序与乱序插入、不变量、区间扫描、重复键和异常测试，缺实现失败 evidence/v0-red.txt； V1：插入递归处理叶页及内部页分裂，右子树最小值分隔，审计与查询通过（5种阶数各200连续插入、各101随机排列插入，逐步审计；见 evidence/v1-test.txt）。V2：SVG 实际模型树及 next，查询路径高亮、输入加载队列与单步插入，撤回重放。V3：桌面/手机浏览器真实回归，非空错误处理、范围/撤回/阶数切换、页面无横向溢出，截图 evidence/desktop.png、mobile.png。

## 复现
node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py（如果封装损坏，设为实际 Chromium binary）。作者测试非独立评审。
