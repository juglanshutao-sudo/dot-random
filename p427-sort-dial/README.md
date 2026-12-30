# 标签排序实验室 P427 v0.1.0
打开 index.html，无网络。文件标签如 file2/file10 与带重音标签排序是列表界面的实际需求：MDN Internationalization 指出本地化字典序与 code-unit 数值比较不同，数字串也需可按数值排序。
已核实参照：[MDN Collator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator)，[ECMA-402](https://tc39.es/ecma402/2026/)，[MDN Array.sort](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort)，[MDN Internationalization](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Internationalization)。
范围：1–120 非空行、每行1–500 UTF16代码单元、6个指定locale、4敏感度、numeric布尔；不比较耗时或宣称哪种语言更正确。相等时保留输入顺序；基准UTF16亦稳定；逆序对包含不同索引的同名标签，两种稳定序的相对位置反转；相等对按当前collator比较为0的不同索引对。
实验：288组真实 Chromium143.0.7499.0（2宽×6语言×2 numeric×4 sensitivity×3固定原创数据）。复算用Python独立UTF16排序和已记录native全对比较矩阵，不伪造其他语言规则。逆序对范围0–54，相等对0–20；数字组file100与file2关系随numeric翻转。数据并不代表所有词/locale版本。归档 evidence/experiment.json.gz 和原始 SHA256，重跑环境必须注明浏览器版本。
V0：先写单测并记录缺模型失败。V1：实现规范与实际比较。V2：浏览器 UI、长标签、修改清旧与全部组合实测；V3：独立语言Python复算每组顺序、稳定性、逆序和等价对。
复测：node build.cjs; node model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。evidence 包含双宽图及各阶段日志。作者测试不等于独评。
