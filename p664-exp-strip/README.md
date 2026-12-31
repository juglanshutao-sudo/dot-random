# P664 复指数环带 v0.1.0
需求：复变函数初学者常混淆 exp 的局部共形与全局单射；直角网格、环带及虚部周期副本提供可视理解。
实际检索参考：
- https://kleinex.mit.edu/~dunkel/Teach/18.04_2019S/notes/1804_Main.pdf — exp映射、射线圆及条带
- https://people.math.wisc.edu/~fwaleffe/M321/complex-maps.pdf — 极坐标及2πi周期
- https://complexanalysis.org/web/sec_exponential-function.html — 基本半开条带唯一代表
- https://tartarus.org/gareth/maths/Complex_Methods/rjs/conformal.pdf — strip→sector/annulus
有限闭矩形窗口四档：四分之一/半环、完整一周与双周重合。e^(x+iy)=eˣ(cos y+i sin y)，横线映辐射段，竖线映圆弧，导数尺度eˣ及雅可比e^(2x)，主辐角(−π,π]；所有闭窗内相差2πi的探针位置标出。开宽2π条带缺边界射线、半开宽2π唯一代表；无穷条带才是完整扇/环域，非有限窗口。两图等尺度各自归一。输入越界拒绝并清旧值，左图点击移动。
V0 模块缺失红测；V1 exp/探针；V2 4961点独立模长、周期位移与中心差分导数，周期最大差9.24e−15、导数2.18e−10，边界副本计数与越界拒绝。V3 真 Chromium1440/320四窗口、周期双点、陈旧、非法、点击、无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
