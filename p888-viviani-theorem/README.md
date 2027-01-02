# 三条垂线，不变的和（P888）
离线交互几何：拖点与调边长，实时画三条垂直线、垂足和有向面积，演示 Viviani 定理及外部点的有向推广。按 A,B,C 逆时针定向，边向量与 P−A 的二维叉积除以边长为内向有符号距离。垂足通过向量正交投影推导。内部绝对值和与有向和均为高度；外部只有有向和恒定。
## 参考与实际需求
- [Hans Samelson, Proof without Words: Viviani's Theorem with Vectors, Mathematics Magazine 76(3), p225 (2003)](https://www.jstor.org/stable/i361551)：向量法、原始数学期刊。
- [Wolfram 原创演示：A Visual Proof of Viviani's Theorem](https://demonstrations.wolfram.com/AVisualProofOfVivianisTheorem/)：可交互几何可视化教育需求；本作使用自行推导的有向距离与外部点、非复制页面。
- [Fermat-Torricelli revisited](https://link.springer.com/article/10.1007/s00591-025-00402-y)：原著数学文章以面积法证明定理并联系课程，支持可视化教学。
未宣称真实教师要求。仅等边三角形、不涉及一般三角形错误推广。
## V0—V3
测试先于模型（v0-red.txt）；V1 实现距离与投影，对 21,513 个内部、外部点的有向和及垂足、普通距离反例进行数值测试。最大残差 1.42e−14。V2 实现 SVG 拖动、预设、动态面积和读数，回归测试与脚本语法验证。V3 检查极端外部坐标垂足超画布问题，扩大图框并维持等比缩放；中心设定保留实值输入，显示3位小数。实际 Chromium 启动受限，browser_test.py 已可复验；无虚构截图。独立评审待完成。
