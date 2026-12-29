# 等高线墨图 · Contour Ink / P24

[离线打开 index.html](index.html)，原创生成地形版画。选择种子、四种墨色、8–40 等高层、起伏强度与线宽、可选地貌反相和高度标尺。图由本地生成，不含实际地理数据。SVG 矢量图可编辑，亦可实际下载1600×1360像素PNG。无需额外依赖，无音乐。
## 机制
固定88×72离散格，从种子生成七个旋转椭圆岭/谷叠加三角函数纹理，归一化到[0,1]。行进方格：按阈值判断每格四角，在线性插值的边间生成线段，四边全相交时用平均格心相对于阈值的规则选择两条配对。路径未进行全局多边形拼接或拓扑优化；到网格边界时可为开放线，只有归一化的虚构高度，不代表真实海拔。标尺是虚构归一化参数示意，与线条本身的实际高度值不逐条标注。相同参数重现 SVG，相位不存在；并非首批潮汐织纹的流线积分，算法和艺术表达均不同。
## 三个核实参照（原文档）
- [USGS Topographic map 定义](https://www.usgs.gov/faqs/what-a-topographic-map)：参考等高线连接同高点的意义。本作不是真实地形/制图导航。
- [D3 contour](https://d3js.org/d3-contour)：使用行进方格从规则数值格中生成轮廓多边形；本作独立实现单阈值线段和版画风格，不使用其代码和多边形输出。
- [scikit-image Contour finding](https://scikit-image.org/docs/stable/auto_examples/edges/plot_contours.html) 与 [find_contours API](https://scikit-image.org/docs/stable/api/skimage.measure.html)：线性插值、轮廓边界开放与对角歧义；本作采用格心平均判定而不主张等价于其拓扑连接方法。
## V0–V3
候选：墨纹、流场、等高线、粒子、三角网、热图。选择虚构地形轮廓而非再次制作流场。视觉对比：电子地形热图、黑白测线、纸质褐墨、平面彩色地图；选择纸墨版画，同时保留夜靛青绿朱砂三种材质。V0：确定性水准场、边相交与四边歧义纯格验证。V1：参数界面与单SVG版面。V2：真实 SVG 下载解析和 PNG 位图下载用 PIL 验尺寸非纯色。V3：截图检查墨线偏淡及底部排版，增强线宽/透明度，修正“编号”文案为“高度标尺”，再跑浏览器回归。
## 证据
CHROME_BIN=/path/to/chromium python browser_test.py：固定配方相同 SVG、换种子改变结果；二点交叉格和四边鞍点格验证；归一化场有限、实际 SVG XML可解析、PNG像素尺寸及非纯色验证，切换色谱/反相、桌面和390px不溢出。evidence/test.log、截图、实际导出。作者自测，独立评审及远端保存待确认。

0.1.1：独立界面评审补充种子空值检查，明确拒绝清空/分数，显式 0 保持合法；真实 Chromium 回归。


## 最终独立验收
本交付快照对应版本 `0.1.1`，入口 SHA-256 `b368dcd3d90595750c9d28d96b9a3d44f47e374ed1b7292c24aa18e2a6ad4e08`，由 1 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/legacy-review/P24-v0.1.0.md)
- [独立评审记录](../_lab/reviews/batch-02/legacy-review/P24.md)
