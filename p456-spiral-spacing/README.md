# 螺线等增与等比
本地双击 index.html，阿基米德 r=r₀+bθ 与对数 r=r₀exp(kθ) 同域比较。限定圈数1–6整数、r₀ 1–100、末初半径比1.1–20。共同端点和转角T=2πN；b=(r₁−r₀)/T、k=ln(r₁/r₀)/T。每圈交点分别增量2πb及倍率exp(2πk)，两图同尺度，进度滑杆显示切线（dx/dθ,dy/dθ），外向径向与前进切线的锐夹角 atan2(r,r′)。弧长用解析式：Arch (F(r₁)−F(r₀))/b，F(r)=0.5(r√(r²+b²)+b²asinh(r/b))；log (r₁−r₀)√(1+k²)/k。曲线采样720段，仅可视化，不代表解析长度用折线累加。非黄金比例断言，非工程设计建议。
## 核实参考和实际需求
- [OpenStax Calculus volume2 Polar Coordinates](https://openstax.org/books/calculus-volume-2/pages/7-3-polar-coordinates) 大学极坐标教学及阿基米德螺线。
- [MathWorld Archimedes’ Spiral](https://mathworld.wolfram.com/ArchimedesSpiral.html) 弧长及线性角度半径公式。
- [MathWorld Logarithmic Spiral](https://mathworld.wolfram.com/LogarithmicSpiral.html) 常切径夹角及指数半径。
- [Encyclopedia of Mathematics Archimedean spiral](https://encyclopediaofmath.org/index.php?title=Archimedean_spiral) 理论弧长公式及几何定义。
## V0–V3
V0 数值切线与弧长先写测试，模型不存在红灯；V1 解析几何模型；V2 54组弧长与2048区间 Simpson 独立复核、端点和增长模式、数值导数及边界；V3 两真实浏览器宽度三组极端/常规参数、滑杆0/100/58%、所有SVG几何bbox及页面溢出、空结果清理验证。
复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
