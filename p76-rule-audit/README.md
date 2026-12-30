# P76 规则光谱
纯本地合成软件QA与有限布尔规则审计。1–8个不同条件（逗号间隔）；最多80行。每行 0,1,- | 输出，条件数匹配，0否、1是、-通配。输出为非空字面字符串（不解释表达式）；空白行忽略，规则ID用原始行号。全集2^N，各组合独立可行；命中一条为唯一、零条缺口、多条且输出集合只有一个为同值重叠、多不同输出为冲突。逐规则计算命中数和唯一输出贡献数（即某命中组合中仅该规则贡献相同结果的次数），若贡献为0，单独删除仍保持每个组合的输出集合。不能同时删除所有标冗余规则，也不保证不改变规则计数/顺序/DMN hit policy。CSV始终全表，输出集合JSON，防公式前缀。
## 核实需求与参照
- [ISTQB Decision table testing](https://glossary.istqb.org/en_US/term/decision-table-testing)：黑盒测试组合条件与结果。
- [OMG DMN 1.4 §decision table hit policy](https://www.omg.org/spec/DMN/1.4/PDF#page=81)：重叠需明确命中策略；本工具保留所有输出集合，不执行任一 DMN 策略。
- [Camunda Hit policy](https://docs.camunda.io/docs/components/modeler/dmn/decision-table-hit-policy/)：Unique禁止多匹配，Any允同结果重叠；因此审计区分同值与冲突。
## V0–V3
V0 测试前置（完整、冲突、合取冗余、空规则、语法错误）；V1 全枚举精确计算与可单删定义；V2 交互编辑、矩阵、过滤和全表CSV；V3 Chromium真实输入/错误/导出/手机适配截图与断网确认。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
