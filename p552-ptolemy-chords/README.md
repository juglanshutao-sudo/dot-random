# P552 托勒密弦长账本 v0.1.0
需求：初学几何常混淆对边与对角线；实测弦长乘积、可变形圆内接例子和离圆反例帮助理解定理的必要条件。
参考（实际检索）：
- https://mathworld.wolfram.com/PtolemysTheorem.html — 定理
- https://pryor.mathcs.wilkes.edu/mth243/Ptolemy.pdf — 大学几何课程证明
- https://ijgeometry.com/wp-content/uploads/2019/09/14-32.pdf — 凸四边形的当且仅当
- https://f-bakharev.github.io/en/olympgeom_en/ptolemy_en/index_en.html — 四点不等式
A固定0°，B/C/D依次严格增加，R 0.5–6，D径向倍率0.6–1.4。各边与两对角线按同一坐标距离计算，颜色标识两对边项，比较对角线积和对边积之和。共圆等式、移离圆变不等式，离圆并不保证凸。非共圆四点仍满足 Ptolemy 不等式；不是用有限采样代替证明。提供正方形和离圆按钮，变参清旧结果，无无效角度。
V0 模块缺失红测；V1 实现；V2 989随机不重合角组：独立半角弦长公式与乘积等式、二种D离圆倍率不等式，正方形/重复角拒绝；V3 1440/320 正方形/离圆、三角组、陈旧清除、非法输入、SVG标签边界/无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
