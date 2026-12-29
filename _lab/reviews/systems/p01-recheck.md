# P01 v0.1.1 独立修后复验 · systems — PASS
index.html SHA256 e0edf5b451dceef3f657d89808b33cf5900d0ee83e0ca16058a782a72595b22f；model.js SHA256 951113438c6561a08857bb13b4af4430ed653dcdd140692bbb9ee28d169c3b88（模型未改）。未参与该修正。
- 真实 Chromium 158 file:// 入口先改 P=3，不点运行，状态“参数已修改，请重新计算。”且导出禁用；重新点击运行，导出恢复，实际下载CSV 403行。页面错误为空。关闭 V2 初审数据陈旧问题。
- 重新执行 `node _lab/reviews/systems/models_verify.cjs`，40样本、33非对齐一致法优、7对齐无差，最大支反力误差1.142e−12、镜像误差2.722e−14、解析差0；已知中心位移通过。
- 浏览器命令 `CHROME_BIN=/path/to/chromium python _lab/reviews/systems/mechanics_recheck.py`；实际日志 [models_recheck.log](models_recheck.log) [mechanics_recheck.log](mechanics_recheck.log)。本方法与已发现问题独立复验通过，真实OS/结构工程边界不改变，完整交付仍须根整合另两名独立职责及远端核验。
