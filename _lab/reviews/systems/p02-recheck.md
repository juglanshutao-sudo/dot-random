# P02 v0.1.1 独立修后复验 · systems — PASS
index.html SHA256 cf2828ac6cbcd83c1d6234760647b38436252068127041c9208cdf89190d83d8；model.js SHA256 5065485d5d10aaf38c3be953400ffc130af5f0999bc5468cfa1ac796aa6bb037。未参与该修正。
- 模型反例 `pose(100,100,80,90,0,1)` 现在为 unreachable；`pose(100,100,80,80,0,1)` 为 coincident。追加52个角度点的两支路长度闭合及交叉方向检验通过。
- 真实 Chromium 158 file:// 入口修改 a=70 尚未应用，状态“杆长已修改，请应用杆长。”，导出禁用；点击运行恢复下载，实际CSV362行。实际界面设置同心不等半径后显示不能闭合、等半径显示同心，与数学情况一致，两项初评问题关闭。page errors=[]。
- 实际查看作者新版桌面和390px截图，杆号、输入、传动角与虚实分支能分辨，窄屏单列完整，作为普通项目作者测试外的视觉核查。未实物验收。
- 独立再现 `node _lab/reviews/systems/models_verify.cjs`、`CHROME_BIN=/path/to/chromium python _lab/reviews/systems/mechanics_recheck.py`；[实际日志](mechanics_recheck.log)。本独立范围通过。
