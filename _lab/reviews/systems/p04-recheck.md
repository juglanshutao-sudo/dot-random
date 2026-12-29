# P04 v0.1.1 独立修后复验 · systems — PASS
index.html SHA256 14286ce071daf0fb1e3d5f4a88482a325995e519f8047726ad97f3349d0c184a；model.js SHA256 61498cf0933a2f485f465f38299be0a94cef54151d7742e3b885e0cee73ee8aa。无作者改动参与。
- 真实 Chromium 158 file:// 编辑 freq=6 时提示“输入数据已修改，请重新生成或导入。”并禁止导出旧数据；重新生成后下载恢复且 CSV 202行。page errors=[]，初评数据陈旧问题关闭。
- 独立运行全部270组合，结果不变：拟合优91/劣179，f1/noise.15/w11 RMSE 11.31593784→1.72900643，f8/noise0/w31 4.32746263→76.15498670，否定普遍优越的结论保持。
- 再现 `node _lab/reviews/systems/models_verify.cjs`、`CHROME_BIN=/path/to/chromium python _lab/reviews/systems/mechanics_recheck.py`；[实际模型日志](models_recheck.log) [浏览器日志](mechanics_recheck.log)。当前方法角色和所提缺陷的独立复验通过，物理测量未验收，另外角色及远端验收由根核实。
