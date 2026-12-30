# 球面映镜
双击 index.html，使用球面角（南极0°，北极180°）或平面u,v−10..10，显示同一点在单位球与平面z=0，北极明确无有限像。径向剖面（不表示方位正负），平面二维坐标保留方位；北极附近剖面缩放，球可能很小。用圆截面 x+bz=0 的反向代入，b=0 为直线，其他为圆，自动缩放显示。
参考与真实需求：[华盛顿大学几何课堂](https://sites.math.washington.edu/~king/coursedir/m445w03/class/01-29-Stereographic1.html) 同赤道平面约定；[Ball State 数学课讲义](https://www.cs.bsu.edu/homepages/hfischer/math345/stereo.pdf) 圆线性质；[MathWorld](https://mathworld.wolfram.com/StereographicProjection.html) 常见球面投影。V0 先写正反向及圆线代入测试红灯；V1 数学模型；V2 双图、两种输入即时更新；V3 实际双宽边界与图形。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
