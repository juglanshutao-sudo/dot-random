# P27 版本 0.1.1 独立复验 — PASS

审核者：mechanics（非作者）；入口 SHA256 `3c97accc414ed2d3bf5f4c593202ba7af129bad433041bf92df9ca8b1b7beae5`。

原报告 P27.md 保留。重新执行 `python p27_verify.py`，Python 独立生成 HLS 和 RGB 候选以及 WCAG 对比度，160组和288可行候选距离验证结果不变：HSL胜27、RGB胜69、32平、各法144可行、16初始达标、16由黑白端点证明不可达；未见数值舍入差异。证据 p27-retest-evidence.json。

另执行 `python input_retest.py`，真实 Chromium：删除 seed、小数 seed 均拒绝计算且禁用实验导出；显式0随后可运行并导出160组 JSON，JSON明确 seed=0；无页面异常。证据 input-retest-evidence.jsonl。通过本轮修复复验，仍不推论全站可访问性或感知距离。
