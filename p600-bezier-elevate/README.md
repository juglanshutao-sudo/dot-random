# P600 升阶不变曲线 v0.1.0
需求：CAD中拼接 Bézier 曲线或提升控制点自由度前需统一阶数而保持几何；可编辑原控制点并查看升阶后的控制多边形、曲线和数值。
参考（实际检索）：
- https://graphics.cs.niu.edu/csci490j/notes/bezier.pdf — 升阶公式
- https://people.eecs.berkeley.edu/~sequin/CS284/LEC98/L3.htm — degree elevation 与相邻曲面匹配
- https://web.csl.cornell.edu/courses/cs5620/lectures/08_Modeling2.pdf — de Casteljau / Bernstein 定义
三个原始二/三/四次控制多边形，升阶1/2/3/5/7，编辑原始控制点坐标0–10，曲线采用迭代 de Casteljau，401等参数样点比较。首尾不变，第 i 点为线性组合 i/(n+1) P_i-1 + (1-i/(n+1)) P_i；使用稳定差值形式避免边界常数舍入超界。t滑块不重建几何。有限采样仅验证，理论恒等来自 Bernstein 基底关系；不会自动改变曲线形状。
V0 缺模块红测；V1 500个随机点组、50500样点对独立 Bernstein 直接求和及 de Casteljau，发现所有控制点恰等10时旧凸和有舍入超界导致拒绝，保留 V2 红测后改稳定差值，重跑最大差1.28e−14、边界常数精确，重复点/首尾测试通过。V3 初始 Chromium 测试 range.fill(".73") 是 Playwright 不合法格式，保留历史日志与 .py.txt，改用"0.73"后1440/320实际通过15配置/控制点编辑/参数滑块/非法输入/清陈旧/无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
