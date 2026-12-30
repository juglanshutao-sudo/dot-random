# 玫瑰周期谱
双击 index.html；整数1–12选取分子分母，约分成p/q。双奇最小正周期qπ，否则2qπ；因为 cos(kθ)的频率及方向同时回到同号，或半圈同时变号。复指数表示 z=(e^{i(1+k)θ}+e^{i(1−k)θ})/2，二频率须同为整周期（k=1 时零频自动满足），故约分后奇偶公式成立。完整曲线的不同尖端为 p 或 2p，分数频率花瓣可能交叠。导出当前迹线 SVG，折线有限采样。无外部资源。
真实参考与公开需求：[OpenStax 预科极坐标图](https://math.libretexts.org/Bookshelves/Precalculus/Precalculus_2e_%28OpenStax%29/08%3A_Further_Applications_of_Trigonometry/8.05%3A_Polar_Coordinates_-_Graphs)（教材课堂真实需求）、[MathWorld](https://mathworld.wolfram.com/RoseCurve.html)、[Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Roses_%28curves%29)。
V0 写奇偶与全144组周期测试并记录无实现红灯；V1 实现约分和连续轨迹；V2 导出含进度的SVG；V3 实际双宽控制、SVG检查。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
