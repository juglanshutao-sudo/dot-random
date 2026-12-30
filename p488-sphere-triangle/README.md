# 球面三角面积镜
双击 index.html，经纬输入3点，纬±90°、经±180°，球半径0.1–1000。三个球面点选择最短大圆弧，围成小于半球的非退化球面区域；稳定立体角式算球面过量、切向向量夹角显示三内角与角和；弦三角形面积通过空间叉乘。图沿平面弦三角形法向正交投影，三个角点及短弧均在可见半球；投影不是曲面积。近重合/近对跖角距阈值1e-8 rad，绝对行列式<1e-10拒绝近同大圆和高敏感情形。理想球面，不代表地球真实椭球。
## 核实参考及实际需求
- [Princeton Girard theorem visual proof](https://vanderbei.princeton.edu/WebGL/GirardThmProof.html) 球面角过量面积、图解教学需求。
- [UCLA spherical trigonometry lecture notes](https://www.math.ucla.edu/~robjohn/math/spheretrig.pdf#page=17) Girard 定理、球面几何。
- [Cambridge Observational Astronomy: Applications of spherical triangle](https://www.cambridge.org/core/books/abs/observational-astronomy/applications-of-the-spherical-triangle/CE38CBF686F0037883855572DD1C3CC9) 天球三角实际学习需求。
- [CUNY Geometry of the Sphere 4](https://www.math.csi.cuny.edu/~ikofman/Polking/gos4.html) 球、平面角和差异。
## V0–V3
V0 解析八分球及例外测试先写，无模型失败；V1 稳定立体角与大圆弧，初始自测误设球面面积一定≥弦面积，真实随机反例失败（保留原失败日志）。V2 用 l’Huilier 独立半角法500组复核、方向交换、弧点单位范数；89球面小于弦、411大于弦（不是分布泛化）。一实际反例纬经[30.367629,80.165146,41.722113,41.998463,−45.625298,153.325598] R=1，球面0.292462，弦0.400873；UI新增反例预设并明确无固定大小顺序。V3 双宽四预设、近大圆拒绝、半径1000、SVG bbox与无溢出。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
