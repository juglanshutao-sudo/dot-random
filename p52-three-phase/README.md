# P52 · 三相接线验算 v0.1.0

直接打开 `index.html` 即可完全离线运行，不需要依赖或服务器。输入平衡正序 ABC 电源的线电压、频率、每相负载阻抗，比较星形与三角形连接的电压、电流、功率。只用于基础电路教学，不能替代实物接线、电气安全核定或选型。

## 需求与参照

- [James M. Fiore：Three-Phase Connections](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/AC_Electrical_Circuit_Analysis%253A_A_Practical_Approach_%28Fiore%29/09%253A_Polyphase_Power/9.3%253A_Three-Phase_Connections)：三相线相量差异及平衡连接公式。
- [James Kirtley：Line-Line Voltages](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electro-Optics/Introduction_to_Electric_Power_Systems_%28Kirtley%29/03%3A_Polyphase_Networks/3.03%3A_Line-Line_Voltages)：线电压相量差、√3 与相角关系。
- [Fiore：Polyphase Power Exercises](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/AC_Electrical_Circuit_Analysis%3A_A_Practical_Approach_%28Fiore%29/09%3A_Polyphase_Power/9.6%3A_Exercises)：公开课后练习明确要求求线/相电压电流及含复数负载的功率，构成本项目需求证据。

## 模型与手算对照

虚拟电源中性点 N；以 V_AN 为 0°，正序 ABC；支路电流方向为 A→N、B→N、C→N，或 AB、BC、CA。线电流从电源流向负载。相电压 Y 为 V_AN 等；Δ 则为 V_AB=V_AN−V_BN 等。负载阻抗相同 Z=R+jX。相电流=相电压/Z；Y 线电流等于相电流；Δ 的 I_A=I_AB−I_CA 等。复功率按两种独立表达式交叉校验：相支路复功率和与相对虚拟中性点的电源线电流复功率和。另显示线电流总和、|S|−√3 V_LL I_L。

默认 V_LL=300 V、R=30 Ω、X=40 Ω、f=50 Hz：
| 接法 | V_phase (V) | I_phase (A) | I_line (A) | P (W) | Q (var) | S magnitude (VA) |
|---|---:|---:|---:|---:|---:|---:|
| Y |173.2051|3.4641|3.4641|1080|1440|1800|
| Δ |300|6|10.3923|3240|4320|5400|

相量以 RMS 储存，瞬时波形使用 √2 倍峰值，计算一个周期121个样点（含两端）。平衡同阻抗情况下瞬时三相总有功功率为常数。相量各有独立刻度；零源的相位不可定义，零电流不显示虚假相角。功率因数基于阻抗。纯电抗的有功理想为0，显示的微小残差是浮点舍入误差。X 为当前频率下直接输入的电抗，改变 f 只改瞬时波形周期，不会重新计算 X。范围 V_LL 0–10000 V、R=0–10^6 Ω、X 绝对值≤10^6 Ω、f=.1–1000 Hz，|Z|≥.001 Ω。严格平衡、正序、纯正弦、理想稳态，不支持不平衡、线路损耗、故障、零序或实际安全判断。

## 实际迭代与复验

- V0：先写 7 项模型测试，见 `evidence/v0-red.txt`；新增复数与 Y/Δ 模型，才测试通过。
- V1：绘制实际连接端点、支路与电流方向，加入电压与电流相量图、数表。
- V2：加入同线电压同阻抗的 Y/Δ 对照，以及即时功率与三项交叉校验。
- V3：解决 DOM 输入修改后旧结果失效需求，加入 CSV、纯电阻/感性/容性例子；完成零源、错误输入、移动端和离线验证。

重建：`node build.cjs`。模型测试：`node --test test.cjs`（实测 7/7，原日志 `evidence/unit-tests.txt`）。用户入口测试：`CHROME_BIN=/path/to/chromium python browser_test.py`（Python Playwright；真实 Chromium file://、离线）。实测切换 Y/Δ、线相倍率、感性/容性、下载 CSV、零源、非法阻抗使旧结果失效、390px 移动宽度，日志 `evidence/browser-tests.txt`，附实际截图。`index.in.html`、`app.js`、`model.js` 为源码。作者已验证，尚待他人独立复核。
