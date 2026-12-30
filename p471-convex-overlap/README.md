# 重叠面积双镜
双击 index.html，20对凸多边形，选16/32/64/128格网，左为实际交集（边界裁剪及鞋带公式），右为中心采样，全部面积按单位方形比例，四档实际数据和固定CSV。输入坐标在单位方形，含顺逆时针、包含、分离、重合、点边接触、极薄交集及12组固定LCG参数的椭圆上等角凸多边形。仅有限浮点评估，非任意精度。
## 实验
Sutherland–Hodgman 逐边裁剪，叉积容差1e-12，输入顺时针时反序；连续近重合顶点清理，面积小于1e-14视零。独立 Python 从输入包含顶点和线段交点的候选集构建凸包复核全部20交集，另以射线奇偶+边界距离复核80组中心采样。平均绝对面积误差16/32/64/128分别 0.00487644/0.00149220/0.00035567/0.00027783，最大误差分别0.0390625/0.0132125/0.00221927/0.00277871。7个相邻分辨率绝对误差反增；特设共享边恰过16格中心给零真实面积、正采样面积。此口径将边界计入；不证明高分辨率必逐级改进。
## 核实参考及真实需求
- [University of Illinois Chicago graphics clipping lecture](https://www.cs.uic.edu/~jbell/CourseNotes/ComputerGraphics/Clipping.html) 多边形裁剪与区域可见性教学需求。
- [WPI Computer Graphics: from Pixels to Scenes](https://www.cs.wpi.edu/~matt/courses/cs543/book/book.pdf#page=30) 凸裁剪和Sutherland–Hodgman分支规则。
- [University of Waterloo CS488 notes](https://student.cs.uwaterloo.ca/~cs488/q.pdf#page=8) 凸边界半平面与交点算法。
- [Polygon Clipping: Analysis and Experiences](https://www.sciencedirect.com/science/article/abs/pii/B9780127082400500162) 真实高分辨率图形中算法实验需求。
## V0–V3
V0 模型缺失测试红灯；V1 生成凸形、裁剪及采样与边界单测；V2 80实际配置和独立候选顶点凸包、奇偶测试；环境缺少Shapely，保留真实依赖错误，改用NumPy独立候选法而非编造GEOS输出；V3 双宽实际20对切换、共享边反例、CSV字节匹配与无溢出。
复验 node --test test.cjs; node generate.cjs; OPENBLAS_NUM_THREADS=1 python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
