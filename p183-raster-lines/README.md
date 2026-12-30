# 像素轨迹争议室 P183
浮点 DDA 逐步累加 vs 标准整数 Bresenham 两轴更新，端点整数−12…12。独立几何最近判据：固定主轴每个整数位置，逐一扫描次轴整数候选，最小 |dx*(cy-y)-dy*(cx-x)|，整数精确无浮点；并列均合法。DDA Math.round 平局朝正无穷，整数算法按方向更新。两法均取端点，集合对称差不按顺序。假设像素集合相同、反向不变、每点最近；有限全穷举9×9端点共6561有向线段（含退化）、无需随机种子，八象限全覆盖。
## 参照与用途
- [UIUC CS418 DDA/Bresenham](https://courses.physics.illinois.edu/cs418/fa2026/text/dda.html)：两算法和光栅化教学。
- [Stanford CS248 Rasterization](https://www.graphics.stanford.edu/courses/cs248-05/scan/scan1.html)：线绘制、浮点增量及光栅边界。
- [MIT Bitmap Graphics course notes](https://pdos.csail.mit.edu/~rsc/pike84bitblt.pdf#page=54)：整数增量和方向分支。
不是速度benchmark、抗锯齿或连续线覆盖。全枚举有限区域不能证明任意坐标（重复端点、重复斜率均保留）。V0 先红端点、平局及反向；V1 两法及独立判据；V2 SVG并列/差异、逐段导出；V3 真浏览器统计、反向、坏输入和CSV字节核对。完整逐段计数 CSV、像素序列/候选 JSON。复现 node --test test.cjs；python build.py；CHROME_BIN=/path/to/chromium python browser_test.py。

实际反例段数：{"diff":964,"revD":168,"revB":2000,"ties":2000,"badD":0,"badB":0}。
