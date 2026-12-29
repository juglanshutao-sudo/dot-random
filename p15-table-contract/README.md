# 表格契约 / Table Contract — P15
**真实需求工具：将 CSV 导入前的数据质量条件写成可复用契约，定位出错记录、保留原值及安全导出合法行。** 面向小型日志、教研数据或批次表格维护者。真实需求证据来自 Frictionless Table Schema 与 Great Expectations 的官方验证工作流程，不是市场或访谈结论。

## 立即体验
双击 `index.html`。从本地加载 UTF-8 CSV 或粘贴数据，进入右侧 JSON 契约；可根据表头生成字符串规则，编辑字段类型及条件，导入/导出契约 JSON。点击验证，查看合规行数、不合规行数、错误类别、记录编号、原因和原始值。按代码筛选、100条分页；下载含原值与契约的完整 JSON 报告，或导出合法行 CSV。任何输入改动使结果失效，重新验证才可导出。

## 契约与技术机制
```json
{"fields":[{"name":"id","type":"integer","required":true,"unique":true},{"name":"day","type":"date"},{"name":"x","type":"number","min":0,"max":10},{"name":"status","type":"string","enum":["ok","fault"]}],"allowExtra":false}
```
支持 string/integer/number/date/boolean；日期 YYYY-MM-DD 含闰年验证，整数安全范围，数值必须有限。required 拒绝全空白值、unique 依据类型转换后值比较（数值 01 与 1 相同；字符串保留原始空格），不统计空白；enum 只支持原始字符串；数值 min/max 包含端点。字段名大小写敏感且唯一，契约字段必须出现，额外字段依据 allowExtra。非法规则立即报错。严格双引号转义，字段内 CR/LF 可保留，表头错误停止行验证；记录编号含标题（=1），不等于物理行号。
导出的合法 CSV 采用双引号与 CRLF，可能被电子表格解释为公式的前缀加单引号（含负号/正号，故安全 CSV 并非原字节复制，不作为原始数值备份）；JSON 报告保留原值。单文件离线，至多100万字符、5万记录、100契约字段。无数据库、无跨表外键、无外部API；本 JSON 是自定义子集，非完整 Frictionless/GX 兼容。 
难点：正确解析引号和多行字段；重复首条和后续都应标错；阻止错误/陈旧数据导出。高目标：稳定规则、可追踪原值和可检查导出，不因规则失败默默删除数据。

## 三个已核参照（2026-12-30，阅读官方工作流/规范）
1. [RFC 4180](https://datatracker.ietf.org/doc/rfc4180/) — 按 CSV 引号、双引号转义及一致列数制定解析测试。
2. [Frictionless Table Schema](https://specs.frictionlessdata.io/table-schema/index.html) — 声明字段结构和逻辑值约束的真实生态需求。此项目精简为本地可编辑子集，不支持完整类型/外键体系。
3. [Great Expectations uniqueness](https://docs.greatexpectations.io/docs/reference/learn/data_quality_use_cases/uniqueness/) — 行级数据质量和重复标识检查；本工具提供双方重复记录根因，不实现生产数据流水线。
作为明确需求的补充，[GX schema validation](https://docs.greatexpectations.io/docs/reference/learn/data_quality_use_cases/schema/) 支持上游数据表结构变化会影响下游处理的工作流。

## 设计、测试、阶段
视觉比较：①双栏契约编辑台（选，左数据右规则，结果在下）；②传统表格全屏（难查看规则）；③一步一页向导（无法快速回看原始输入）；④错误地图 Bento（不适合长错误文本）。保持中性纸面、明确报错色、表格分页。
|阶段|目标、实际变化、验证|剩余|
|---|---|---|
|V0|独立严格CSV状态机、类型/闰年、可复验固定测试|无所有方言兼容承诺|
|V1|完成输入、契约编辑、行错误分类、分页、导出复读|不做云同步|
|V2|作者自检清除旧结果、双方重复报错、优化重复首次记录查找、加CSV公式前缀保护；回归测试|独立审核待办，不计V2独立闭环|
|V3|契约/报告导入导出，真实浏览器、390px截图和错误恢复验证|大表在实际设备的性能仍需专项测量|

`node build.cjs` 生成 index.html；`node test.cjs` 验证引号、BOM、多行、非法宽度、数值、日期、重复、错误契约、安全导出；`CHROME_BIN=/path/to/chromium python browser_test.py` 检验示例、筛选、错误恢复、JSON/CSV读回及宽度。证据 [模型](evidence/model-test.txt) [浏览器](evidence/browser-test.txt) [桌面](evidence/desktop.png) [小屏](evidence/mobile.png)。Dot / systems 作者验证，远端保存和独立评审由根负责。

## 独立初审后修复记录
0.1.1 独立评审发现根级拼写错误或未实现 primaryKey 可静默忽略。新增根级未知字段拒绝，仅允许 fields/allowExtra；单元和真实浏览器回归。旧契约编辑立即禁导出行为保留。修复版待独立复验。
