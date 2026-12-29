# RC 瞬态轨迹 · P17

离线双击 index.html。改变电阻、电容、任意初始电压和最多30段阶跃 CSV，观察源、电容电压、带正负号电流、逐段初末值和能量。以游标查询任意时刻；充放电单段预设和从实际操作导出的 CSV 带明确定义。用户备考电路曾希望直接从原题知如何起步；这里以真实教材的 RC 解法为依据，**不是该课程原题**。 
   
## 机制与数学
模型仅是理想正电阻、理想电容、理想分段恒压源串联（也可输入事先正确化简的 Thevenin 等效量）；未仿真真实开关、漏电、ESR、过流、额外电感、稳压器，不提供实际电气接线或安全认证。每段 v(t)=V+(v初−V)e^(−t/RC)。实现以 expm1 稳定算小时间差，段末作为下一段初值；段界电压连续且电流可跃变，CSV 记录左右两个样本，游标默认右。支路电流 i=(V−v)/R，正向定义为流入电容正极。恒压段源功 V·C·(v末−v初)，热量 1/2 C(V−v初)²(1−e^(−2Δt/RC))；源功可为负。电容能量变化 Δ(1/2 Cv²)，核对 W源−Q电阻−ΔU=0。每段在均匀网格基础另加 τ 附近自适应采样点，以保留快变化。图为采样曲线，不应当作数值积分的输入。

输入限 R=1–10⁹Ω、C=0.001–10⁶µF、初值/源±100V、每段0.001–10⁹ms；仅防数值表示失败，非设备额定值。所有编辑先清旧运算，禁止误导出。

## 三个核实参照（2026-12-30 公共资料）
1. [OpenStax University Physics 10.5 RC Circuits](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits)：教材明确 KVL 充/放电、RC 时间常数及其电流，属学习需求；本作增加任意初值和串段状态。
2. [MIT OCW 6.071J Forced response of RC circuits](https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/4b6a5fe626d65de20ceb97d8d23f38a4_transient1_rl_rc.pdf#page=9)：教材步进源与初始电容电压，作为非零初值参考；本作不含其他线性网络求解。
3. [All About Circuits RC/L/R transient voltage/current](https://www.allaboutcircuits.com/textbook/direct-current/chpt-16/voltage-current-calculations/)：用户工作流的初值、终值和指数公式；本作以能量账本与可导出轨迹扩展解释，不复刻其全部电路示例。

## 阶段与证据
V0 解析公式、已知τ、分段电压连续、电流跳变及能量守恒的 Node 测试；V1 实际离线工具、循环电路图和两条坐标图、游标、CSV；V2 作者真实 Chromium 操作发现测试脚本需要检查参数修改后的数据失效和极小输入，对应回归；独立评审尚未闭环。V3 增加τ附近适应采样，对比能量、负源功、资料边界。视觉方向比较了纯公式纸面、示波器暗图、动画回路和图解波形账本（选）。实际截图桌面/手机均查阅，移动视窗和错误后禁导出实测。 
`node build.cjs` 重建；`node --test test.cjs`；`CHROME_BIN=/path/to/chromium python browser_test.py`（Python Playwright）；[模型日志](evidence/unit-tests.txt)、[浏览器日志](evidence/browser-tests.txt)、[桌面](evidence/desktop.png)、[390px](evidence/mobile.png)。原创 JS/HTML/CSS，无外部依赖。仅作者验证待独立审查、未远端交付。

### v0.1.1：空输入边界修复
独立复核发现 P18 的空合格下限会被 JavaScript 隐式变为零；同类入口已统一修复：显式区分空字符串、无效数字和真正输入的 0，计算入口拒绝无效字段、清空旧结果及禁用导出。原版测试证据保留后缀 v0.1.0，新版回归脚本 `python empty_input_test.py` 全数控件留空以及显式零路径进行真实 Chromium 验证。P20 的 FK、外边界快捷入口同样纳入。


## 最终独立验收
本交付快照对应版本 `0.1.1`，入口 SHA-256 `cb465fb9d3f5d36ea73e09e4cab157dd987c65004bc6ca00e17a5a753eada1fb`，由 1 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/legacy-review/P17.md)
