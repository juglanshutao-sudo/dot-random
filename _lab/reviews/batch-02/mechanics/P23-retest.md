# P23 版本 0.1.1 独立复验 — PASS

审核者：mechanics（非作者）；入口 SHA256 `0051f0b8e0c9c0df41d151ebb793553a74e82ddb70a3208690d7fd19a3d49241`。

原始独立报告 P23.md 保留。重新执行 `python p23_verify.py`，独立 Python LCG 与逐占用像素检查 60 组配对、120 布局与原结果一致：短边 58 胜、2 负；原种子35、41反例与超大零件边界仍成立。新版独立原始证据 p23-retest-evidence.json。

另执行 `python input_retest.py`，真实 Chromium：删除 seed、设小数 seed 后运行实验以及放板均拒绝，CSV和实验不可导出，旧布局不残留；显式 0 可计算、可导出60组CSV，其首种子为0；无页面异常。证据 input-retest-evidence.jsonl。通过本轮修复复验；结论仍限定样本与特定算法。
