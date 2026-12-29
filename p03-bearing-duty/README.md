# 轴承工况账本 · Bearing Duty Ledger

## 目的与使用

面向机械设计作业、台架运行时间谱记录与初步寿命估算。载荷方向和轴承型号确定后，速度和工作载荷不一定恒定；如果直接按时间求算术平均载荷，可能掩盖瞬间高载的疲劳损伤。本作接收已经换算好的等效动载荷 P（kN）、小时数和 rpm 的 CSV，查看多工况 L10 基本额定寿命、各工况寿命消耗和目标寿命反求 C。直接双击 `index.html`，预置样本可立即计算，也可粘贴自己的三个列。导出数字工况账本。

## 模型、假设与风险

每个工况转数 Nᵢ=60 nᵢ tᵢ；p=3（球）或 10/3（滚子）；基本额定寿命 L10（百万转）=(C/P)^p。周期损伤 Dᵢ=(Nᵢ/10⁶)(Pᵢ/C)^p，按转数加权 P_eq=[ΣNᵢPᵢ^p/ΣNᵢ]^(1/p)，假定该周期重复，日历小时（含停机）= Σtᵢ/ΣDᵢ。以 ΣDᵢ 归一化各段消耗。目标 C 通过逆式求解。所有转数为零拒绝计算；零载导致理想无限值明确标识而非认证；静止段只计入总小时，静载损伤不建模。对照的时间算术均值是刻意错误的教学基线，不用于工程判断。

本工具仅计算基本滚动疲劳额定寿命（理论上 90% 的统计额定寿命），不保证任一具体轴承达到该时长。**P 不是原始合力**；未由径/轴向分力、轴承种类和方向计算 X/Y，未判断静载安全、疲劳极限、配合、润滑、污染、安装、温度、振动、保持架、磨损、超速和最小载荷。本作不是工程认证或选型批准工具，实际设计使用制造商完整资料。输入使用统一量纲，负数、非有限值、空值、全停和非法行均拒绝。

## 需求证据与三个参照（核查 2026-12-30）

1. [SKF Size selection based on rating life](https://www.skf.com/group/products/rolling-bearings/principles-of-rolling-bearing-selection/bearing-selection-process/bearing-size/size-selection-based-on-rating-life)：制造商明确将变化载荷归并为恒定载荷直方图，依据各工况转数比例评级；这是本作用户工作流证据。只覆盖其基础疲劳模型。
2. [NTN 技术说明 Load rating and life](https://www.ntnglobal.com/en/products/catalog/pdf/2203E_a03.pdf#page=2) 与 [Bearing load calculation](https://www.ntnglobal.com/en/products/catalog/pdf/2203E_a04.pdf#page=4)：依据基本寿命及阶梯负载转速和工作时长，核对转数加权。本作将每个工况贡献可视化；未实现目录型号计算。
3. [FVA rolling bearing calculations](https://doc.fva-service.de/knowledgebase/en/root-rolling-bearing-calculation.html)：参考基础和修正寿命区分；本作没有 ISO 281 修正因子或内部载荷分布。文档核验，不是软件实体验证。

## V0–V3 与证据

- V0：单工况已知百万转基线、变速度权重、细分不变性、停机段、反算、输入错误，6 个实际 Node 测试通过（[日志](evidence/unit-tests.txt)）。
- V1：实现输入验证、分段账本、归一损伤条、寿命与 C 计算、导出。
- V2：实际 Chromium 操作和下载测试，第一次窄屏发现 1.4px 横向溢出；柔性布局改为 minmax(0,1fr) 并复测。**此为作者自审，独立审查待执行。**
- V3：新增错误算术平均基线及明确停机、理想零负载的语义；用纸质工况账本视觉（选）表现审计路径，另考虑仪表暗色、电子表格和单张寿命卡，三者都不如可比较工况贡献。
- [真实桌面](evidence/desktop.png) / [390px 手机](evidence/mobile.png) / [浏览器日志](evidence/browser-tests.txt)。

完整源码原创，无第三方依赖。运行 `node build.cjs`、`node --test test.cjs`、`CHROME_BIN=/path/to/chromium python browser_test.py`（需 Python Playwright）。

## v0.1.1 独立初评问题修复

额定载荷 C 及目标时长实施输入上下限；非有限及非零真实工况数值下溢拒绝。编辑 C、目标、工况 CSV 时清旧结果、禁用导出。极小 C=1e-300 不再产生无穷、NaN。 作者回归增加对应边界和陈旧状态浏览器检查；独立复验待签。
