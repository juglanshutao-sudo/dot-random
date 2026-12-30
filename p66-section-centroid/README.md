# P66 截面形心工坊
直接打开 index.html，纯离线。组合矩形、圆及双直角边沿正x、正y的直角三角形；教学计算，不作真实机械安全设计。

## 已核实参照和公开需求
- [Engineering Statics: Centroids using Composite Parts](https://engineeringstatics.org/composite-parts.html)：组合面积法、带孔实例与公开习题，明确要求用子面积求组合形心。
- [Engineering Statics: Composite Shapes](https://engineeringstatics.org/Chapter_10-moment-of-inertia-of-composite-shapes.html)：各组成的平行轴惯性矩相加、孔洞扣减。
- [Engineering Statics: Parallel Axis Theorem](https://engineeringstatics.org/parallel-axis-theorem-section.html)：同方向平行轴的惯性矩修正 Id=Ic+Ad²。

组件 x,y 是包围盒左下点，单位mm，以全局 x向右、y向上定义。圆宽和高相等。局部形心矩形为(w/2,h/2)，圆半径r与同中心，三角形为(w/3,h/3)；局部 I_x 矩形 wh³/12，圆 πr⁴/4，三角形 wh³/36；Iy交换w/h，Ixy为矩形和圆0、三角形−w²h²/72。面积加权求形心，孔洞给面积和惯性矩负号。惯性积为 ∫xy dA（不是惯性张量非对角项）。组件矩形边可相贴，但同符号包围盒内部不重叠；孔洞包围盒须严格在一个实体矩形内部。保守几何验证可能拒绝实际上合法的圆/三角拼接或孔洞；不支持真正任意几何布尔运算。限制1–12件，x/y ±10000，宽高0.1–10000 mm。不推断材料强度、弯曲应力、连接性能或设计安全。

手算：8×6矩形面积48，形心(4,3)相对左下，Ix=144、Iy=256 mm⁴；10×10方形中心半径1圆孔，面积100−π，Ix=10000/12−π/4。L案例70×15+15×55，面积1875。单位测试亦核验直角三角形惯性积、相接矩形及非法孔洞。

## 实际迭代
V0 先写六项测试并确认失败，再实现求解。V1 组件编辑与矢量图，独立形心轴、孔洞。V2 分解表与三个可复现案例，展示有符号局部面积和惯性矩。V3 参数修改立即失效、非法几何拒绝、真实浏览器增删组件、空值、390px离线验证。

`node build.cjs`；`node --test test.cjs`（6/6）；`CHROME_BIN=/path/to/chromium python browser_test.py`。原始日志和真实桌面、移动截图见 evidence。待独立复核。
