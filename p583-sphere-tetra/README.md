# P583 四面体球面实验 v0.1.0
需求：隐式曲面网格化用于 CAD/体积估算、可视化时，有限分辨率产生体积偏差。以球体解析体积和真实提取网格量化差异。
参考（实际检索）：
- https://davc.hpc.mil/gettingStarted/Marching_Tetrahedra.html — 四面体等值面分类
- https://cgl.ethz.ch/teaching/scivis_common/stuff/StuttgartCourse/VIS-Modules-05-Volume_Visualization.pdf — 1/3和2/2交叉情况
- https://www.byclb.com/TR/Tutorials/volume_rendering/ch1_1.htm — 体绘制与四面体网格
每格一致拆成沿体对角线6个四面体（非5拆法）；球隐式 f=p·p−r²，换号边线性插值，2/2交叉四边形固定对角切分。外向定向后以三角面有向四面体体积求和。原始三角形线框为透明正交投影，旋转仅更新视图；OBJ含每三角形三个独立顶点未合并。域完全容纳球，四档格数8/12/16/24及三个半径0.8/1/1.2。不是GPU性能实验或通用网格质量承诺。
V0 核心缺失失败；V1 球正体积与细化测试；V2 12组合原始全部三角面，独立 Python 排列坐标步进构造四面体、截交后 SciPy ConvexHull 体积求和；核对网格面数、闭合边恰2次（坐标取10位小数）、面朝外，最大体积差9.99e−13；有限网格均低估。R=1 N8 724三角面、误差−11.6003%，N24 6268面、−1.33174%。原始JSON gzip无损及解压SHA。V3 双宽度12配置、旋转、OBJ下载、参数变更清旧值及无横溢出。
复现 node test.cjs; node generate.cjs > /tmp/p583-raw.json; gzip -c /tmp/p583-raw.json > evidence/raw.json.gz; sha256sum /tmp/p583-raw.json; OPENBLAS_NUM_THREADS=1 python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
