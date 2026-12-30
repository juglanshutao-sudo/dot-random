# 矩形裁线实验
闭矩形[0,10]×[0,8]；6种固定分布（内部、宽范围、短段、同左、水平、垂直）×3种子×12=216，另12显式边/角/点案例。整数输入、有理数参数准确约分：CS每次截端计算原线参数及区域码，LB逐半平面收缩t；整数精确无浮点边界偏差。退化点内保留参数[0,1]，外拒绝。独立边界参数交点集合与Python Fraction验全部228。计量CS区域码计算/交点比/循环轮次、LB实际半平面约束/非平行比，均非同成本单位，不比较运行时间或复杂度优劣。可证伪假设两法精确一致；固定样本不推广任意分布。raw JSON、CSV、node generate_data.cjs，python verify_raw.py。
- [Line clipping综述原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9605407/)
- [1993 machine-independent clipping比较论文](https://www.sciencedirect.com/science/article/pii/009784939390050J)
- [Computer Graphics and Geometric Modeling教材线剪裁](https://www.nzdr.ru/data/media/biblio/kolxoz/Cs/CsCg/Agoston%20M.%20Computer%20Graphics%20and%20Geometric%20Modeling.%20Implementation%20and%20Algorithms%20%28Springer%2C%202005%29%28920s%29.pdf#page=88)
V0红；V1精确算法和独立oracle；V2双图统计/CSV；V3两宽各36代表选项（含全部12特殊）及完整CSV。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
