# P57 料账勘合
双击 index.html，粘贴固定四列的平面 CSV（part,qty,unit,spec）。严格零件号、单位、规格作字符串比较（去首尾空格，大小写敏感）。重复同一零件号且规格单位相同可汇总并明确重复行数；任何规格或单位冲突，列出每组数量，禁算差值。本地运算，导出全部报告，不读写原文件。数量采用 6 位小数整数表示，支持 15 位整数输入；不能自动换单位、解释树形子装配、采购或检测缺漏行。
## 真实需求及参照
- [Autodesk BOM Comparison](https://help.autodesk.com/cloudhelp/ENU/PLM-360-User/files/UG-BOMTAB-BOMCOMPARE.htm)：两版物料清单逐项属性对照的明确需求。
- [Autodesk Inventor Quantity](https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-Help/files/GUID-37BA8DB6-E39C-4C96-AAF1-E7B342F20D0E.htm)：实例数量与单位数量的区别；本工具仅汇总提供的平面数量。
- [RFC4180](https://www.rfc-editor.org/rfc/rfc4180.html)：CSV 逗号、引号、换行字段规则。
## 版本迭代
V0：CSV 字段状态机及精确小数；evidence/v0-unit.txt。
V1：数量对照、重复、单位规格冲突、较大值、CSV 公式文本防护；evidence/v1-unit.txt。
V2：桌面双清单、差异筛选、CSV 报告、修改后禁导出。
V3：Chromium 验收 CSV 下载、无效值和窄屏检查。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。
