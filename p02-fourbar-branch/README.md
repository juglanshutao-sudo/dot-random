# 四杆分支追踪 · Fourbar Branch Lab

## 目的与实际流程

面向机构学学习和概念机构设计：闭链的几何可达性、装配支路以及传动角比只看动画重要。直接打开 `index.html`，录入同一单位的四杆长度；调节输入角或以实际播放跟踪选定装配支路；另一侧交点用虚线显示。导出 0–360° 一圈可达坐标和传动角 CSV。双摇杆预设展示不能完成整个旋转的机构。

## 机制和适用范围

固定 O₁=(0,0)、O₂=(d,0)，输入曲柄端点 A=a(cosθ,sinθ)。B 是以 A 为心、半径 b 和以 O₂ 为心、半径 c 的圆交点；使用有向 A→O₂ 左右支路保持装配身份。圆间距离超出 [|b−c|,b+c] 时为不可达；相切为共线奇异位形，同心且等半径不选任意解。传动角是连杆与摇杆两条直线的锐角，0° 为共线。角度扫掠每 1° 采样，可能漏掉非常窄的可达区或未落在采样点的死点。连续可达判据另用 d±a 与闭合范围的极值关系，Grashof 判据报告独立于所选输入杆的长度分类；同心退化会打断唯一性。动画在不可达、相切或同心处暂停，不自动跨支路。只算理想平面刚体铰接位置，无动力、间隙、干涉、自碰撞或力传递模型。传动角不是实际效率。

## 真实需求与优秀参照（2026-12-30 查公开文档）

- [MotionGen 两位姿综合](https://docs.motiongen.io/docs/geometry-constructions-for-mechanism-design/two-position-synthesis) 和 [运动综合入口](https://docs.motiongen.io/docs/category/kinematic-synthesis)：实际设计者需要机构的预期位姿、可达性和连杆路径。本作是前向闭合、分支诊断工具，不实现自动路径综合。
- [MathWorks Simscape Mechanism Degrees of Freedom](https://uk.mathworks.com/help/sm/ug/mechanism-degrees-of-freedom.html)：四杆闭链为 1 DOF 的典型教学工作流；本作手动或时间驱动一个角度即可复现位姿。未实现产品的动力学求解能力。
- [HUST 开放教材：Introduction to Mechanical Design and Manufacturing](https://dlib.hust.edu.vn/bitstream/HUST/25474/1/OER000004504.pdf#page=209)：参考机构位置和传动角章节的图示诊断；此处把传动角范围与可达性同步展示，未覆盖整套机构设计。

需求依据是公开教材和设计工具工作流，不是用户访谈或市场量化。核心难点为双交点的分支身份及退化几何状态；不确定性主要是采样遗漏窄区间和浮点近切误差。

## 证据与迭代

- V0：闭合、左右镜像、不可达/退化、非法尺寸，5 个 Node 真实测试（[日志](evidence/unit-tests.txt)）。
- V1：装配图、另一支路、关节路径、动画暂停、全角扫描、参数、CSV。
- V2：作者 Chromium 操作实测：双分支切换、播放、不可达、非法输入和 CSV 下载；**独立审查未执行**。
- V3：定量显示闭合误差、连续可达性与离散角传动角最小值，明确同心状态，手机不横向溢出。视觉方向比较：工程蓝图（选，双分支和路径层次清楚）、拟物台架、四杆数学表、3D 透视；后二者易模糊几何关系。无连续自动动画直到用户点击。
- [真实桌面](evidence/desktop.png) / [390px 手机](evidence/mobile.png) / [浏览器日志](evidence/browser-tests.txt)。

源码 JS/HTML/CSS 原创，无第三方依赖，`node build.cjs` 重建；`node --test test.cjs`；`CHROME_BIN=/path/to/chromium python browser_test.py`（Python Playwright）。

## v0.1.1 独立初评问题修复

区分同心且半径相等（无唯一解）与同心且半径不等（不可达）。编辑杆长时即刻暂停、清旧位形与结果、禁用播放和下载。杆长范围验证并补同心反例测试。 作者回归增加对应边界和陈旧状态浏览器检查；独立复验待签。
