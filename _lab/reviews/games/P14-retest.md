# P14 独立复验 · R1 已关闭

**PASS**（原初评保留 P14.md）。Dot games 未参与修复。冻结新版本 index.html SHA-256 53ed34c43c593724d2ba23ebe6565336d9de9382ccaaca45b396246ae98953e9，model.js SHA-256 19978bdf360e7d6f6f7c5455e40280a71e997573756a4978d716ed76cfd9ea5d。

作者把时间和数值限制在 10¹² 范围并兜底拒绝非有限恢复值。独立复制新版本后重跑 Node test.cjs 与真实 Chromium 158 全流程，PASS；额外复现原输入 t,value = 0,1e308 / 1,空 / 2,-1e308，状态解释数值范围，禁用导出、清空指标；再导入正常首尾缺失和内部 t2 数值，恢复线性4，首尾留空、无真值列。无浏览器JS异常。

14 {"status": "时间和数值绝对值须在 10¹² 的范围内，避免极端量级溢出", "export_disabled": true, "metric_cleared": true, "valid_again": true} PASS, page errors []

日志：[重跑](P14-fixed-rerun.log) / [独立缺陷复验](P14-fixed-extra.log)。此次关闭 R1，不扩张为真实安全关键采样系统认证。
