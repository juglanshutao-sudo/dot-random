# 回纹空间图册 P184
离线双击 index.html，阶1–7，四递归象限着色或单色，可逐点播放、暂停、调整已走点数、导出当前有限SVG。构造四子曲线：交换坐标、上/下平移、右下平移、末段交换反射；以屏幕坐标 y向下，首左上末右上。每阶2^k×2^k点，4^k−1邻边。有限阶非连续填面。
## 核实参照和用途
- [Wolfram HilbertCurve 文档](https://reference.wolfram.com/language/ref/HilbertCurve.html) 递归四杯与整数格路径。
- [MathWorld Hilbert Curve](https://mathworld.wolfram.com/HilbertCurve.html) 极限空间填充及不同构造。
- [John Skilling 2004 Programming the Hilbert curve](https://pubs.aip.org/aip/acp/article-abstract/707/1/381/719611/Programming-the-Hilbert-curve?redirectedFrom=fulltext) 空间索引编程背景；本实现自行递归而非照抄论文算法。
V0 先红端点/唯一格点/邻接/文件；V1 递归四象限；V2 阶数、播放、单色、四段、当前导出；V3 真实双宽7阶、部分SVG解析、播放暂停及单点。node --test test.cjs；python build.py；CHROME_BIN=/path/to/chromium python browser_test.py。无网络资源。
