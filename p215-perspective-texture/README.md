# 深度纹理验算台
4个原创投影三角×6种深度模式=24组，相机针孔 z>0，屏幕顶点×深度为实际三维顶点。每个三角用16阶重心格153点（含边界）；直接屏幕重心仿射、1/z校正法、独立3D射线平面交点及最大法向分量的二维投影叉积重心求真值。UV在三个顶点为(0,0),(1,0),(0,1)。误差为欧氏UV；double代替符号精确，样本非世界面积均匀。可证伪：等深两法一致；不同深度存在仿射误差、透视≤1e−10。拒绝 z<.2/非有限/投影或3D退化；不实现近面裁剪和遮挡。双画布另用逐像素平面内取样棋盘纹展示。
- [UIUC CS418 DDA](https://cs418.cs.illinois.edu/website/text/dda.html) 透视插值课程。
- [Smith College CSC240](https://www.science.smith.edu/~nhowe/teaching/csc240/lect/vid16.pdf#page=4) UV/z和1/z教学。
- [University Freiburg](https://cg.informatik.uni-freiburg.de/course_notes/graphics_06_texturing.pdf#page=25) 透视纹理属性及wclip；本相机w=z。
V0先红实验/边界；V1两插值及3D独立参考；V2棋盘画布/可选样本；V3双宽实测统计、下载逐点CSV。原始完整3D顶点及点数据 evidence/experiment.json/CSV。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。

真实统计：点数 3672，全体仿射最大 0.7468395815170032，透视最大 1.7064485218555137e-14。
