# 叠格光纹室
两个原创二维正方栅格叠加；独立周期8–40、相对转角±30°，每0.25步，SVG图幅600。对应两个基频向量差，另轴旋转90°，周期1/|Δg|；当两层相同无有限周期。橙色虚线只是理论预测，不是测量图。透明几何栅格，不模拟衍射、真实波传播；高次谐波和栅格显示可能带来其它结构。相同周期小角、平行周期差和完全重合预设，图层开关，可导出当前纯SVG。
- [Marquette University 低频摩尔纹](https://academic.mu.edu/phys/matthysd/L1980210.htm) 平移/旋转几何。
- [Exploratorium Tinkering](https://www.exploratorium.edu/tinkering/tinkering-moire-patterns) 公开代码艺术实践需求。
- [University of Arizona Outreach](https://wp.optics.arizona.edu/oscoutreach/moire-patterns/) 网格覆盖与周期角度课堂实验。
V0先红解析式/零频/导出；V1稳健频差公式；V2双栅格与独立预测图、预设；V3真实1440/320滑块和SVG解析。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。无外部资源。
