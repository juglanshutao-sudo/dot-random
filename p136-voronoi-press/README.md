# 多边窗花室 P136
双击 index.html。1–30生成点；点击添加、拖动或坐标精确编辑、点间至少3、删除/撤销。每个站点独立以矩形初始多边形作逐半平面裁切（平方欧氏距离化简为线性不等式），不引入外部D3；得到真实有界凸多边形。调色、边线宽、显示点和SVG导出（显示关时选择模式保留淡点供编辑，导出的点开关严格同步）。导出坐标六位小数，浮点近似，非加权；不做拓扑鲁棒精确有理计算，SVG不包含原始编辑会话可恢复数据。
## 核实参照与需求
- [Boston University geometry processing](https://cs-people.bu.edu/edchien/gpcourse22/07-delaunay-deck.html)：Voronoi半平面交。
- [MathWorld Voronoi Diagram](https://mathworld.wolfram.com/VoronoiDiagram.html)：最近生成点意义。
- [D3 Voronoi bounded cells API](https://github.com/d3/d3/blob/main/docs/d3-delaunay/voronoi.md)：实际工程边界裁切与独立SVG cell绘制需求，未复制代码。
## 迭代
V0 半平面算法、面积守恒与顶点到各站点不等式单测；V1 矩形SVG镶嵌；V2 点编辑、避免重复、输出样式撤销、真实SVG；V3 实浏览添加拖动、输入及空值、样式、导出实际SVG/XML、多边形总面积、删除撤销、双屏离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
