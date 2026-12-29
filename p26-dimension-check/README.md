# 量纲推演尺 · Dimension Check / P26
面向物理/工程入门者核对等式的量纲一致性。下载双击 index.html 可离线操作。在左表自定义物理符号，右表逐行输入等式，读每个左右向量和差指数；下载并重开核对 JSON。

## 支持语法与边界
7个基维按 kg,m,s,A,K,mol,cd 排列，向量指数为整数。内置单位完全列于 model.cjs；包括 SI 基单位、g/mg/mm/cm/km/ms/us/min/h、N/kN/J/kJ/W/kW/Pa/kPa/MPa/V/mV、C/Ohm/Ω/S/F/H/T/L/rad/deg/Hz/mA。只认有限精确名称、区分大小写，变量 ASCII 标识符；按定义顺序查已有变量和单位，禁止覆盖单位名。
- 等式一行一个等号，语法加减、乘除、显式 *、括号、有符号十进数/科学记数及单次整数幂^−8…8；连续幂须通过括号组合。各项向量限±128，比较差向量可达±256。
- 递归下降解析，不使用 eval；加减两项必须相同维度；乘除做指数加减；幂乘指数；数值自身视为无量纲，包括0，不计算实际数值或除零。输入变量上限100、单次表达式3000字符、500符号、64括号深度；等式上限200。
- 同量纲不表示物理意义或数值相同（例如 N*m 和 J）；不同单位的数值比例、绝对温标与温差、函数、隐式乘法、非整数幂、希腊符号变量、矢量/张量、物理前提均不分析。不能据量纲判定上电安全或设计合格。

## 三个优秀参照及真实需求（2026-12-30）
- [BIPM SI 基本单位](https://www.bipm.org/en/measurement-units/si-base-units) 与 [SI Brochure](https://www.bipm.org/en/web/guest/publications/si-brochure)：国际单位体系七个基维与导出单位语义，决定单位表与量纲表达。
- [NIST SP330](https://physics.nist.gov/cuu/pdf/sp330.pdf#page=21)：实际 SI 手册提供单位关系和表达规范；只核模型中的单位关系，不复制表页、不实现换算。
- [Pint 官方教程](https://pint.readthedocs.io/en/stable/getting/tutorial.html)：用 is_compatible_with() 判断相容量纲，并将量纲不一致视为转换错误，说明研发/科学技术中的真实一致性检查需求。本作聚焦透明指数证明，不执行 Pint，也不具备完整 Pint 单位库。
- 真实需求来自上述 SI 手册和成熟 Pint 工具的公开量纲检查工作流程；没有进行访谈或课堂成效试验。

## 设计、阶段
方向选四：公式计算器、根据信号逐步化简、工程表格、双栏校验台；选择最后者以并排变量声明与等式，再逐条指数向量展示。主要难点是未知语法不能猜测意义、加法异常需定位；最大不确定性为用户输入数学符号的习惯，严格限语法。
V0：6项模型测试红→绿。V1：离线输入、逐条检查、错误区分与JSON下载重开。V2：作者 Chromium 端到端与异常输入。根代理指出合法±128各端差可达256，回归先红→修正相对差计算。V3：向量每格标单位与指数，保留真实浏览器及7项Node证据。evidence/ 中有 red/green、V3-red、final-node-tests、browser-test、desktop/mobile截图、result.json。独立评审待执行，不声明完整交付。
重建 `node build.cjs && node --test`；`CHROME_BIN=/path/to/chromium python browser_test.py`。


## 最终独立验收
本交付快照对应版本 `0.1.0`，入口 SHA-256 `5624422fe8b6bb0fff9389b1a2b3667c23314d9f35654e8280aaca4ebec57958`，由 2 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/root/P26.md)
- [独立评审记录](../_lab/reviews/batch-02/systems/P26.md)
