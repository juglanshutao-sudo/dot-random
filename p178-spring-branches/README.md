# 弹簧支路谱
打开 index.html，四个弹簧三拓扑，给定端位移，算等刚度、各簧内力/伸缩/储能及总能量核对。不含实际机械安全结论。串联节点无外力、并联同位移；负位移仅表示理想压缩。图示不按真实尺寸。
公开需求与参照（已检索正文）：
- Idaho State 课堂演示 springs series/parallel：https://www.isu.edu/physics/outreach/physics-class-demos/mechanics/springs-in-series-and-parallel/
- Georgia Tech Physics Book，串并联公式与储能：https://physicsbook.gatech.edu/Spring_Motion
- Western Washington University 实验展示串并刚度比较：https://physics.wwu.edu/series-and-parallel-springs
测试 node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。V0测试、V1三拓扑、V2储能、V3真实离线双宽。仅作者验证。

v0.1.1：任意数值编辑立即清空旧结果并提示待重算，新增真实浏览器红→绿双宽回归。
