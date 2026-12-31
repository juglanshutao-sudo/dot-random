# P632 多面体对偶台 v0.1.0
需求：立体几何从二维课本难观察面顶点互换；对偶的同向旋转和对应高亮用于教学。
实际检索参考：
- https://www.math.brown.edu/tbanchof/Beyond3d.new/chapter5/s5_3.html — 立方体/八面体中心互换
- https://mathworld.wolfram.com/DualPolyhedron.html — 组合对偶关联顶点面边
- https://www.wolfram.georgehart.com/virtual-polyhedra/duality.html — 面中心连接构造
- https://faculty.bard.edu/bloch/math107_notes.pdf — 凸多面体入门定义
三种正多面体（立方体、八面体、四面体）。原每面中心生成对偶顶点，原各顶点的邻面中心按面内角度排序连成对偶面；边由面循环生成，二次对偶归一到同外接球可恢复原顶点。图等比例归一正交旋转，面/点高亮，后侧边虚线按深度中点示意（非完全遮挡）。Euler V−E+F=2，范围仅这里三种规则凸形。
V0 缺核心红测；V1 几何对偶；V2 独立边相邻面对应、Euler、双对偶原顶点归一差<1e−10、三轴坐标旋转保持长度。V3 Chromium1440/320实际三形态、逐元素两种映射选择、旋转改变、复位、不溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
