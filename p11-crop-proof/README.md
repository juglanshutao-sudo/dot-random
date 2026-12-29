# 裁幅校样 · Crop Proof / P11

面向需要把同一张插画或照片交付横幅、方图和竖版的创作者。下载并双击 index.html 即可离线运行；本地 PNG/JPG/WebP，或加载原创几何校样图。原图保持不变。

## 体验
- 点击原图或双滑杆设置焦点；复选框决定是否施加一个轴对齐保护框，用比例滑杆编辑框；保护框超出边界会收缩并反映在滑杆实际值。
- 按每个标准输出画幅（1920×1080、1080×1080、1080×1920）计算最大覆盖裁切；从符合最大交叠的裁框位置中选最接近焦点者。不能保留全部时显示保护区域百分比。
- 点击“在原图查看”显示绿裁框，橙框代表保护区域。实际导出 PNG 文件，非只显示 CSS 预览。导出尺寸固定，低清输入允许上采样。
- JSON 记录含原图、焦点和保护框、选中视图与当时结果；重开时验证输入并重新计算。最大输入 15 MiB、解码后24MP；JSON重开23 MiB；不上传网络、不会处理超出格式的图片、不分析 EXIF 的完整语义，也不做自动主体识别。

## 参照与需求依据（2026-12-30）
- [GIMP Crop 工具文档](https://docs.gimp.org/3.0/en/gimp-tool-crop.html)：支持固定纵横比、裁框位置及构图参考，具体说明多画幅裁切的操作需求。此工具一次显示三种格式，不追赶 GIMP 编辑功能。
- [MDN object-fit](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)：cover 等值说明图像覆盖容器时会裁掉超出部分。和 [object-position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position) 对照焦点问题。
- [MDN Canvas drawImage](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage)：画布可使用源图矩形到输出矩形，支持真实像素导出。未运行 GIMP，只实际验证浏览器 Canvas。
- 用户此前请求多张单独年度报告图片和不同画幅创作；需求是从这些常见发布工作流程推断，未虚构访谈或使用量。

## 核心、设计、证据
核心是固定画幅最大裁框、按横纵单独求最大交叠的可行起点区间，再以焦点为次级代价；两项难点包含保护框比某一裁框大时的明确损失、预览和实际输出匹配。四方向考虑暗房接触印、并排横竖裁台、图层编辑器、移动优先向导；选择偏摄影校样的原图+三视图布局，避免大图遮挡。最大不确定性是无真实复杂图片的人类构图评价，不主张自动选出最美画面。

- V0：5项 Node 测试红→绿，含 16:9、保护框位置移动、不可保全提示、随机边界与非法尺寸。
- V1：实际本地图片、原创样图、滑杆、焦点点击、三画幅、实际 PNG 各自下载、项目 JSON 重开。
- V2：已作者测试实际 1080×1920 导出，用 Pillow 打开确认像素尺寸和内容非纯色，重新加载 PNG 再从项目文件恢复原样图和选中视图；独立审查尚待。
- V3：作者看图检查响应式后将三张比例不同的卡顶对齐，修正保护框界限，让控件实际显示约束后的值。重新构建复验于 evidence/final-node-tests.txt、browser-test.txt。
- evidence/desktop.png、mobile.png 是 Chromium 作者实测截图；crop.png 是实际下载图，project.json 是真实导出的可重开记录（原创安全样图）。

## 重现
`node build.cjs && node --test`；`CHROME_BIN=/path/to/chromium python browser_test.py` 要有 Playwright、Pillow、Chromium。当前成果尚未独立终审、尚未远端核验。
