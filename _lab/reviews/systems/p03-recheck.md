# P03 v0.1.1 独立修后复验 · systems — PASS
index.html SHA256 2df7d98d4e4aa56922d09ed487198d32c4365d7a4850c60d9532b67e1f22b62c；model.js SHA256 49352fb22c49176c5818fbe63ceb9559ce4b775d2389a8ea03a25f66d509bf4a。未参与该修正。
- 真实 Chromium 158 file:// 入口将 CSV 改成一段工况，未运行时提示“工况或参数已修改，请重新计算寿命。”，导出禁用；点击运行恢复，实际下载CSV仅标题+1工况行，旧4行未被导出。page errors=[]。关闭陈旧结果问题。
- 重新执行独立数值逆算样例；P_eq 3.565654160826242 kN，寿命3063.7254901960778 h，目标反求再代回 9999.999999999993h，静止段损伤占0，全部断言不变。
- 查看作者新版桌面/390px真实截图，三项核心数值清楚，右侧损伤账本与图示能读，手机单列布局，注意其输入输出均非实机认证。
- 再现 `node _lab/reviews/systems/models_verify.cjs`、`CHROME_BIN=/path/to/chromium python _lab/reviews/systems/mechanics_recheck.py`；实际 [模型](models_recheck.log) [浏览器](mechanics_recheck.log)。
