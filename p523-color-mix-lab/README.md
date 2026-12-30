# 颜色混合三镜实验室 P523 v0.1.0
打开 index.html，无网络。实际CSS主题配色、插值与渐变使用不同 color-mix 插值空间会得到不同的显示通道；直接平均非线性sRGB不等价于线性光或OKLab处理，域外颜色还涉及映射。这个工具展示三种真实 CSS 色块，同时独立数学模型与原生像素测量比较，不把颜色空间理论当做人眼实验。
已核实：[CSS Color Level 5 color-mix 工作草案](https://www.w3.org/TR/css-color-5/#color-mix)；[CSS Color Level 4 conversion reference 候选推荐草案](https://www.w3.org/TR/css-color-4/#color-conversion-code)（sRGB传递、XYZ与OKLab转换、色域）；[MDN color-mix](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)；[OKLab原作者数学参考](https://bottosson.github.io/posts/oklab/)。限定两个不透明#RRGGBB输入，A 0–100整数权重、B互补。sRGB直接插值编码RGB；srgb-linear解码sRGB后线性混合再编码；OKLab从线性sRGB通过直接LMS矩阵、立方根、OKLab矩阵，并逆向转换。线性RGB每通道[0,1]（1e-6浮点容差）内才给理论RGB8位量化；域外只展示线性RGB和原生视觉，不声称简单clip或某个gamut mapping算法。UI实际CSS swatch、理论数字分开，并非实时直接读DOM像素。
探索：12个合成色对×5权重(0/25/50/75/100)×2视口=120条件×3空间共360真实Chromium中心像素，5批每宽12色对实际原生CSS截图，另外各宽实际UI色块截图中心检验。独立Python走sRGB→D65 XYZ→LMS→OKLab不同路径并用逆矩阵还原，逐通道比对；OKLab域外12笔排除数值误差比较、保留原生样本。实际统计：
    srgb in-gamut samples 120 excluded outside 0 max abs level error 1 mean channel-max error 0.0667
    srgb-linear in-gamut samples 120 excluded outside 0 max abs level error 1 mean channel-max error 0.0333
    oklab in-gamut samples 108 excluded outside 12 max abs level error 0 mean channel-max error 0.0
    srgb-linear vs srgb actual in-gamut average max channel difference 24.85 max 73 nonzero 72 n 120
    oklab vs srgb actual in-gamut average max channel difference 10.8519 max 96 nonzero 60 n 108
    120 archived native cases / 360 color-mix pixels; independent XYZ-based color conversion and in-gamut comparison PASS

仅本次固定合成色对、Chromium和截图8位通道，不外推主观美感、颜色空间优劣、人类感知、透明混合、其他色域或浏览器。
V0 先写黑白锚点、端点、域验证Node测试缺模型失败；V1实现三空间转换与量化通过；V2原生Chrome两宽120条件/360像素和额外可见UI实测，独立XYZ方法核对域内误差、非法输入清旧和无溢出，保存gzip原始数据与SHA；V3读取120归档记录独立复算与定量差异。作者测试不是独立评审。
复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py（需要Python numpy/Pillow/Playwright）。
