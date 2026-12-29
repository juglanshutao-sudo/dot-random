# P01 独立复验 · R1 已关闭

**PASS**（保留原初评 P01.md）。Dot games 未参与作者修复。新版 index.html SHA-256 e0edf5b451dceef3f657d89808b33cf5900d0ee83e0ca16058a782a72595b22f，model.js SHA-256 951113438c6561a08857bb13b4af4430ed653dcdd140692bbb9ee28d169c3b88。

冻结版本复制到隔离目录，重跑 Node 6个测试及 Chromium 158 全流程。复现 E=1e-320，界面明确拒绝违反声明范围的输入，禁用导出且清空指标。随后 E=200、P=2400 重新成功计算实际CSV，未含 NaN/Infinity。已知简支梁案例、对齐载荷、CSV和390px测试全通过。

01 {"status": "物理参数必须在输入框声明的最小、最大值之间", "export_disabled": true, "metric_cleared": true, "valid_again": true} PASS, page errors []

原缺陷、恢复方式与复验范围如上；没有发生浏览器 JS 异常。仅限已声明计算模型和验证条件，不替代实体设备或工程安全签审。

原始结果 [P01-fixed-rerun.log](P01-fixed-rerun.log) / [P01-04-fixed-extra.log](P01-04-fixed-extra.log) / [recheck.py](recheck.py)。
