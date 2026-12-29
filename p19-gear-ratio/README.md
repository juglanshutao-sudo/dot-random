# 齿数选型台 · P19

## 真实需求和用途
同模数外啮合直齿轮对的概念设计通常需同时考虑整数齿数、目标速比和轴间安装空间。此作离线给定目标 i=主动转速/从动转速、模数、整数齿数上下限、安装中心距范围和误差百分比，在整个允许齿数矩形中无遗漏枚举并排序；点击候选看到节圆与真实尺寸，显示前50项、全部合格候选 CSV 可下载。若中心距内没有满足误差的组合，仍显示最近但明确不合格且禁导出；若无中心距解则清空。不假定全部候选可制造，不宣称用户本人已试用。
  
## 机制与约束
标准外啮合、相同模数、未变位 20° 渐开线直齿。理想运动比 i=z₂/z₁、从动转速绝对值 n₁/i，转向相反；节圆 dⱼ=m zⱼ，中心距 a=(d₁+d₂)/2。错误率为100|i−i目标|/i目标。遍历两齿数的笛卡尔积（最多284²）。模数、目标比、中心距和误差限最多6位小数，用安全整数表示。中心距以2a的整数缩放量判断，误差约束通过 BigInt 有理交叉乘精确判断，不用ε把边界外值算进去；速比误差排序也通过整数比较 |z₂S−z₁targetScaled|/z₁，平局比较中心距、主动齿数及从动齿数。值在显示时四舍五入，CSV保留完整计算值。
  
输入齿数17–300；严格17齿只是约定概念筛选下限，甚至某些理论条件下18齿更合理，**不能据此保证无根切或具备足够接触比、强度、齿廓和加工性**。非变位、安装误差、模数标准系列、材料、润滑、齿侧间隙、磨损、振动、效率、扭矩载荷和安全标准均需额外设计，不生成齿廓/CAM/实体设备控制指令。节圆图不是真齿轮。

## 三个核实参照（2026-12-30）
1. [KHK Speed Ratio](https://khkgears.net/new/gear_knowledge/gear-nomenclature/speed-ratio.html) 及[Number of Teeth](https://khkgears.net/new/gear_knowledge/gear-nomenclature/number-of-teeth.html)：制造商定义齿数、转速比并说明低齿数根切风险，说明真实选型前置任务。
2. [MIT OCW Gear geometry](https://ocw.mit.edu/courses/2-611-marine-power-and-propulsion-fall-2006/0cf4f32cc8e19e5f2db132701f54e475_25gear_geometry.pdf#page=3)：齿轮几何比例和中心距离基础，虽然原课件采用英制 DP，本作统一公制模数。
3. [RoyMech Spur Gears](https://www.roymech.co.uk/Useful_Tables/Drive/Gears.html)：从输入/输出转速与空间再考察强度、磨损、接触比，核实中心距与模数公式；本作仅解决整数初筛，不替代工程设计。

## V0–V3
V0 已知精确2:1、中心距、无解、外啮合速度关系和非法值模型测试；V1 勾选/图、约束、全部候选CSV及无解状态，使用真实浏览器；V2 作者边界状态复验，输入修改后立即清旧结果，独立审查待执行；V3 将原浮点约束升级为精确十进制交叉乘，新增准确中心距3mm距外1e-6反例及选中候选图解。视觉四方向：工程草图+约束账本（选）、3D齿轮（容易误导为真实齿廓）、仅数表、黑幕动态图。真实页面与手机查看，非静态示意图。
  
`node build.cjs`；`node --test test.cjs`；`CHROME_BIN=/path/to/chromium python browser_test.py`。[模型日志](evidence/unit-tests.txt)、[浏览器日志](evidence/browser-tests.txt)、[桌面](evidence/desktop.png)、[390px](evidence/mobile.png)。代码原创，无依赖；独立审核和远端保存待完成。

### v0.1.1：空输入边界修复
独立复核发现 P18 的空合格下限会被 JavaScript 隐式变为零；同类入口已统一修复：显式区分空字符串、无效数字和真正输入的 0，计算入口拒绝无效字段、清空旧结果及禁用导出。原版测试证据保留后缀 v0.1.0，新版回归脚本 `python empty_input_test.py` 全数控件留空以及显式零路径进行真实 Chromium 验证。P20 的 FK、外边界快捷入口同样纳入。


## 最终独立验收
本交付快照对应版本 `0.1.1`，入口 SHA-256 `c24bf598c323ec3f42e54d9596bdda279a30324ba3d4c1d98e345ed7044b7b24`，由 1 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/legacy-review/P19.md)
