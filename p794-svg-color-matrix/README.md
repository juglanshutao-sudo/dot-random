# SVG色矩阵像素标定台 P794 v0.1.0

SVG 图像色相/饱和调整需要知道实际色彩变换与色彩空间；P507 测 CSS滤镜次序、P698 测filterUnits坐标，本项测显式sRGB中的单一feColorMatrix系数及像素。

左色块是未滤参考，右色块为原生输入同色。显式 sRGB、实色不透明、一个滤镜，没有模糊/混合或多滤镜。测试截图核心像素，对照规范矩阵与夹取/量化（允许不超过2个色阶的实现误差）。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feColorMatrix
- https://www.w3.org/TR/filter-effects-1/#feColorMatrixElement
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color-interpolation-filters

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：SVG feColorMatrix hueRotate/saturate 的矩阵计算](https://stackoverflow.com/questions/10907059/consolidate-two-svg-fecolormatrix-filter-effects-into-one-matrix)，本项目仅单矩阵像素校准，不讨论多矩阵合成性能。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 28 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
滤镜显式 color-interpolation-filters=sRGB，独立Python按 W3C 三行系数矩阵计算 RGB、截断与舍入，核心像素残差≤2。左侧未滤样本实际像素精确等于输入，原始截图RGB及PNG哈希一并记录。
