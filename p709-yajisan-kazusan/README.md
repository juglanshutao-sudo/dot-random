# P709 箭语真假
需求：短时逻辑题，新原创四关。与 P613 Yajilin 的封闭单一环路不同，本题不画环，线索可涂黑使其失效，所有白格连通。
- https://www.gmpuzzles.com/blog/2022/02/yajisan-kazusan-by-serkan-yurekli/ — 谜题作者公开规则及在线体验需求。
- https://deceptivepuzzles.wordpress.com/rules/yajisan-kazusan-rules/ — 真假线索规则。
- https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?chlang=en&id=0003T1 — 公开解谜教程与需求。
模型：Python 独立枚举562个合法黑格集并确定性生成四题；JS 检验黑不相邻、白连通、白线索的射线计数，遍历全部65536掩码证明每题唯一。没有复制来源题面。
复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。

## 可复核阶段
V0：隔离的无核心实现夹具执行当前验收测试，确定会失败（回溯构造，非先前历史日志）；V1：核心模型验收；V2：规则、几何或独立数值验证；V3：真实 Chromium 禁外网，分别1440/320宽度交互、无横溢和脚本异常、截图。各阶段输出见 evidence/。
