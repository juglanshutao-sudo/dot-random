# P890 卷积探针 · SVG 像素校准

双击 `index.html`；7×7 矩阵选择不透明或半透明输入，编辑3×3核、divisor、bias、edgeMode、preserveAlpha，点击坐标得到原生 SVG 滤镜读数。实际原生渲染通过 data SVG Image 解码、Canvas getImageData 获取，模型单独计算。异步重绘清除旧读数，避免错配。透明背景棋盘仅表示 alpha。

## 需求与依据
对 SVG 开发者，卷积核方向、边缘取样和 alpha 的行为会影响锐化、模糊、边缘检测等效果；[MDN edgeMode API](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/edgeMode) 提供具体枚举读取需求，不代表有实际客户使用。
- [W3C Filter Effects 1 §9.9](https://www.w3.org/TR/filter-effects-1/#feConvolveMatrixElement)：旋转180°核，边缘模式、输出 alpha。
- [MDN feConvolveMatrix](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feConvolveMatrix)：规范方程的开发例及滤镜颜色空间。
- [MDN preserveAlpha](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAlpha)：保留 alpha 与解除预乘颜色的语义。
本项目与普通卷积演示差异：直接采样真实 SVG 输出并显示原生/预测差值。模型限定 sRGB、逐整数像素取样；在半透明/边界等有预乘及量化误差的情况下，UI只核对 alpha，不冒充跨引擎一致的 RGB 结果。

## 验证
- `node model-test.cjs`：7 个固定独立手算用例，涵盖非对称核方向、三种边缘模式、归一化、bias；从缺少函数的 V0 红测转为 V1 绿测。
- `python browser-test.py`：真实 Chromium 原生像素、中心偏移、duplicate/wrap/none、恒等、半透明 alpha 核对以及桌面/320px 截图；可指定 CHROMIUM_EXECUTABLE。
- V2 检查 JS/HTML 静态结构和异步过期防护。当前云端 Chromium 进程启动受限，原生渲染脚本和 V3 实测截图未执行，保留为待验收。模型通过不等于真实 SVG 通过。

素材为程序生成的 7×7 色块，无第三方图片。
