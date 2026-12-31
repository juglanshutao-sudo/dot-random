# 电偶极子势：远场与消差

比较归一化电偶极子精确势、远场项与相消误差。

双击 index.html，无联网依赖。

## 原理与范围
V = 1/d₊ − 1/d₋ = 4r cosθ / [(d₊+d₋)d₊d₋]；V远 = 2 cosθ/r²。

点电荷位于 x=±1，势以 kq/a 归一化；精确式和远场式都在 θ=90° 为零。图中三条势值按当前最大绝对值缩放；相对误差为无量纲比例。有限参数样本不代表全域误差界。

## 需求依据
物理课程常要求何时允许远场近似；MIT 练习明确要求推导 Taylor 近似。

## 参考
- [OpenStax 电势叠加与偶极子](https://openstax.org/books/university-physics-volume-2/pages/7-3-calculations-of-electric-potential)
- [MIT 电偶极子练习](https://openlearninglibrary.mit.edu/courses/course-v1%3AMITx%2B8.02.1x%2B1T2019/courseware/802x_week04/802x_problemsolving04/)
- [Oxford 电磁学讲义](https://www-herz.physics.ox.ac.uk/teaching/EM_LectureNotes.pdf)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。

### 探索实验结果（有限网格）
运行 `python oracle.py`（mpmath，70位精度），自动生成 247 个案例的 reference.csv 与 experiment.json。覆盖 r/a=1.1 至 10⁶，以及接近 90° 的抵消条件。这个网格内直接相减出现 2 次真值非零却舍入为零；稳定式保留非零值。全网格绝对误差最大值分别约 1.88×10⁻¹⁵（稳定式）与 8.84×10⁻¹⁶（直接相减），所以不能声称稳定式在所有角度都更准确。近点在轴方向远场误差约 7.87（归一化势绝对值）。相对误差在对称轴等势线 θ=90° 不定义。
