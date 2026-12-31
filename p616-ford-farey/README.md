# P616 分数相切图谱 v0.1.0
需求：数论学习中将 Farey 分数、互素整数行列式与相切几何联系起来。选任意两分数比较，不混淆相切与某一固定阶相邻。
实际检索：
- https://mathworld.wolfram.com/FordCircle.html — 圆心、半径、行列式相切
- https://nrich.maths.org/problems/ford-circles — 媒介分数与几何教学
- https://mathcircle.berkeley.edu/sites/default/files/handouts/2021/BMC_Int%20I_Farey%20sequences%20II.pdf — Farey和Ford几何学习
Fₙ递推生成既约0..1分数，圆心(p/q,1/(2q²))、半径同y。|ps−rq|=1 精确整数判定，相切点由两中心按半径比例。相邻必相切，反向不保证在所选 Fₙ 相邻；媒介分数在相切时互素并与原两圆相切。任意两分数同分母界，重合不比较。UI 1..20阶，聚焦或全部（聚焦裁剪其他圆），非相切也显示形式媒介分数不保证约分。
V0 Node模块缺失红测；V1公式与递推；V2 F1..F30独立 gcd 枚举/整数排序对照、3017相邻及每阶全部两圆距离/相切判定、F20全255相切对媒介互素及相切点几何验证；V3 Chromium 双宽度5阶、相邻、非相邻但相切、非相切、相同分数清结果、聚焦及无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
