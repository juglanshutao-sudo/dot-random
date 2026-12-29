# 两杆可达域 · P20

## 用途
学习平面2R机械臂位置运动学：调整杆长和目标坐标，直接观察环形工作空间及正负q₂两根解析支路，点击图选择目标；外边界、等长折叠原点、正运动学反算目标预设。导出关节角、Jacobian行列式和闭合残差。单文件离线，用户备考、机器人入门可作几何实验。没有实机连接或危险/攻击用途，不依据此模型执行现实高速运动。

## 数学模型
L₁、L₂>0；q₁相对+x，q₂相对第一杆；末端 p=(L₁cosq₁+L₂cos(q₁+q₂),L₁sinq₁+L₂sin(q₁+q₂))。理想位置任务环形区域 |L₁−L₂|≤r≤L₁+L₂（全周转动，不含关节角限位）。由余弦定理 cos q₂=(r²−L₁²−L₂²)/(2L₁L₂)，取±acos；q₁=atan2(y,x)−atan2(L₂sin q₂,L₁+L₂cos q₂)。等长且非常近折叠用半角几何改善数值稳定性；等长且精确原点 q₂=180° 任意q₁，无唯一逆解，虚线圆表示肘点轨迹。内外边界两支重合，detJ=L₁L₂sin q₂=0；采用10⁻¹⁰×最大半径作为边界数值分类容差，|sin q₂|<1e-4提示近奇异，正运动学残差同时提供。近边界的标记仅数值/几何提示，不用于决定真实机构的运动约束。
  
杆长限1–1000mm，目标坐标±3000mm，正解角度±360°。不考虑碰撞、机构尺寸、力、速度控制、轨迹规划、限位、冗余、姿态目标或实物安全。图只反映理想教具。

## 三个核实参照（2026-12-30）
1. [Modern Robotics Workspace](https://modernrobotics.northwestern.edu/nu-gm-book-resource/2-5-task-space-and-workspace/) 与 [Inverse Kinematics](https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/)：教学实例明确2R位置下0/1/2个逆解与工作空间；本作补充等长原点无限解。
2. [MathWorks Derive and Apply Inverse Kinematics to Two-Link Robot Arm](https://www.mathworks.com/help/symbolic/derive-and-apply-inverse-kinematics-to-robot-arm.html)：实际运动学教学、符号模型、Jacobian和可视化；本站仅位置解析计算，不提供任务动态与路径执行。
3. [MathWorks LTV Model of Two-Link Robot](https://uk.mathworks.com/help/control/ug/linear-time-varying-robot-model.html)：机器人分析先从末端目标做逆运动学，再进行速度/扭矩与动态控制，本作只覆盖第一阶段。需求证据是公开课程/官方工作流，不是实机或用户验证。

## V0–V3
V0 已知双逆解、内外边界、不可达、等长原点无限解、正向回代、病态/非法输入，模型测试；V1 工作空间交互图、选择目标、正解逆算、CSV；V2 作者 Chromium 检查无解和输入修改后清空旧结果，独立审查待执行；V3 近折叠稳定性、精确屏幕矩阵坐标映射（避免 SVG letterbox 引发指向偏差）、数值残差科学计数、小屏布局。视觉比较：平面可达域图（选，直接表现内外边界）、3D模型、方程板、角度仪表；后二者不利观察两支路。真实截图已查看。
  
`node build.cjs`；`node --test test.cjs`；`CHROME_BIN=/path/to/chromium python browser_test.py`。[模型日志](evidence/unit-tests.txt)、[浏览器日志](evidence/browser-tests.txt)、[桌面](evidence/desktop.png)、[390px](evidence/mobile.png)。原创JS/HTML/CSS、无运行依赖；未独立审查或远端保存。

### v0.1.1：空输入边界修复
独立复核发现 P18 的空合格下限会被 JavaScript 隐式变为零；同类入口已统一修复：显式区分空字符串、无效数字和真正输入的 0，计算入口拒绝无效字段、清空旧结果及禁用导出。原版测试证据保留后缀 v0.1.0，新版回归脚本 `python empty_input_test.py` 全数控件留空以及显式零路径进行真实 Chromium 验证。P20 的 FK、外边界快捷入口同样纳入。


## 最终独立验收
本交付快照对应版本 `0.1.1`，入口 SHA-256 `12c2b42c3fb6947c8cbbd61aae94759bac52256b4b47598ee507a2eacf61d604`，由 1 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/legacy-review/P20.md)
