# P04 独立复验 · R1 已关闭

**PASS**（保留原初评 P04.md）。Dot games 未参与作者修复。新版 index.html SHA-256 14286ce071daf0fb1e3d5f4a88482a325995e519f8047726ad97f3349d0c184a，model.js SHA-256 61498cf0933a2f485f465f38299be0a94cef54151d7742e3b885e0cee73ee8aa。

冻结版本复制到隔离目录，重跑 Node 6个测试及 Chromium 158 全流程。复现7点极小正时间间隔0至6e-320，明确报导数权重无法表示，禁用导出、清空指标。随后正常非均匀二次曲线重新导入，导数与2t误差<1e-9且真实输入无真值列。6个Node测试及合成反例、无效输入、CSV和390px全流程通过。

04 {"status": "时间间隔过小，导数权重无法表示", "export_disabled": true, "metric_cleared": true, "valid_again": true} PASS, page errors []

原缺陷、恢复方式与复验范围如上；没有发生浏览器 JS 异常。仅限已声明计算模型和验证条件，不替代实体设备或工程安全签审。

原始结果 [P04-fixed-rerun.log](P04-fixed-rerun.log) / [P01-04-fixed-extra.log](P01-04-fixed-extra.log) / [recheck.py](recheck.py)。
