# 鞍点分岔
比较固定A配对（上-右、下-左）与渐近判别器，非普遍画线误差实验。156 个交替非零整数角样本，3固定种子各50随机及2精确交叉。独立 oracle 对比边界交点处纵向导数符号：双曲线每一分支的 x 不跨垂直渐近线，而导数符号恒定；导数为零意味着水平/垂直交叉。Q=0特判，非交替及零角拒绝。样本非总体概率估计，拓扑线示意非曲线。可证伪假设：渐近法全部匹配；固定法在全样本亦匹配。原始数据与CSV由 node generate_data.cjs 生成。
- [Nielson and Hamann 原始渐近判别器论文](https://graphics.stanford.edu/courses/cs164-10-spring/Handouts/paper_p83-nielson.pdf#page=3)
- [ETH 教学讲义](https://cgl.ethz.ch/teaching/former/scivis_07/Notes/stuff/StuttgartCourse/VIS-Modules-04-Basic_Maping_Techniques.pdf#page=10)
- [scikit-image API 公开需求：find_contours 对角点连通性选项](https://scikit-image.org/docs/stable/api/skimage.measure.html)
V0先红两项模型测试；V1整数判别/独立斜率真值；V2实验选择与图表、CSV；V3两宽实测全部156项及下载一致性。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
