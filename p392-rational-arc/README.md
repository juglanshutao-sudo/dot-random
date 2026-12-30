# 有理圆弧
对称圆弧半张角α，P0/P2为R(cos(θ±α),sin(θ±α))；P1为切线交R/cosα方向θ；权重[1,cosα,1]得到精确有理二次圆弧。滑杆倍率0.5–1.5改变中权，观测径向误差361样本。R=1–5，张角10–170°，避免180°切线交无穷；权重严格正，t∈[0,1]。SVG是高密折线示意，不把SVG二次多项式误称精确圆弧；数学模型圆准确。独立半径、端点和权重偏离检查。
- [Michigan Tech Shene有理二次圆弧讲义](https://pages.mtu.edu/~shene/COURSES/cs3621/NOTES/spline/NURBS/RB-circles.html)
- [TU Delft CAD精确圆弧权重用途及180°边界](https://repository.tudelft.nl/file/File_07af8652-e98e-416e-8c90-d87cbb3d4c9d?preview=1#page=11)
- [JKU论文圆弧表示](https://www.ag.jku.at/pubs/2009sacj.pdf#page=4)
V0红；V1解析权重及半径；V2图和滑杆；V3双宽54真实精确参数、非精确权重、SVG。node --test test.cjs；python build.py；共享作者锁。
