# 滚轮轨迹三态
轮向右纯滚，顺时针转角θ，轮心(Rθ,R)，描点初相位垂直下方，固定距离d。x=Rθ−d sinθ, y=R−d cosθ，速度为ω倍导数。d/R=0轮心直线，<1短幅、=1标准、>1长幅。外伸描点可越参考线，只是数学假想点非实物穿透；ω=0速度0。正交整周角明确三角值避免尖点假微速度。不用于真实机械安全或运动设计。
公开需求及核实参照：
- UGA EMAT6680 cycloid数学课堂活动，三曲线分类与路程 https://jwilson.coe.uga.edu/EMAT6680Fa07/Shih/AS10/wu10.htm
- Walla Walla University Curtate Cycloid，纯滚动短幅摆线参数式 https://gab.wallawalla.edu/~ken.wiggins/examplesactivities/CurtateCycloid.htm
- UC Irvine Virtual Math Museum Cycloid，点速度与旋转瞬心 https://webapps.math.uci.edu/~vmm/Curves/cycloid/cycloid.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证。
