# 线迹减重试验 P55
离线打开 index.html。选择原创解析轨迹、固定种子、阈值、采样分布，观察 RDP（最大点到端点连线段的距离，超过阈值递归拆分）与径向法（离最后保留点超过阈值才保留，始终保留原始端点）。比较原采样点有向距离与共同细网点有向距离、输出真实256配对CSV。
## 实验/可证伪结果
V0 设定两命题：相同 ε 下 RDP 结果点数总不超过径向法；RDP 的 ε 界也适用于同一解析曲线较密的评价网格。2 种轨迹（波形/回环）、种子101–116、均匀t与偏向起点的t²采样、阈值0.6/1.5/3/6，101输入点，401评价点，256组配对或512次算法运行。两法同输入同阈值。
V1 实现线段距离（投影夹紧0–1，退化线段直接点距）、递归栈 RDP、顺序径向抽点及有向误差；运行实际 Node 数据 evidence/experiment.json。结果256组 RDP 点数均较少，原始采样点超阈值0组；然而 RDP 的401细网超阈值41组。反例波形 seed101 t² ε=.6，RDP 25点，采样max .593591，细网max .630526；径向91点。说明样本内压缩优异与细粒度误差保证不是同一指标。不能推广全部轨迹，401点也非连续证明；有向最短距离可掩盖路径返回和自交，不评价拓扑。
V2 两曲线并排、原始样本与保留点可见，表格均值、反例按钮、CSV。V3 自包含HTML、Node已知直线/三角/退化段测试、真实 Chromium 256数据输出逐行对照与小屏检测。作者自测。
## 参考及需求
- [PostGIS ST_Simplify](https://postgis.net/docs/ST_Simplify.html) 实际 GIS 简化命令、容差与拓扑警告。
- [Mapshaper simplification](https://github.com/mbloch/mapshaper/blob/master/docs/guides/simplification.md) 比较按距离的简化与保持细节的真实工具用途。
- [Simplify2-js](https://github.com/geonome/simplify2-js) 两种明确实现的算法类别（本作原创实现，不移植源码）。
- [LocationTech JTS DouglasPeuckerSimplifier](https://github.com/locationtech/jts/blob/master/modules/core/src/main/java/org/locationtech/jts/simplify/DouglasPeuckerSimplifier.java) 也警告简单线可能失去简单性。
工程需求依据为工具维护者明确的顶点简化工作流；本实验仅教学，不适用于导航测量安全。
复现 python build.py；node --test test.cjs；CHROME_BIN=<Chromium executable> python browser_test.py。
