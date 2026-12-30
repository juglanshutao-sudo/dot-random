# 方块分色铺 P152
双击 index.html。原创64×64图样或本地PNG/JPEG/WebP≤5MB，不上传。图片按比例缩至64×64，透明白底复合；编码RGB方差（各通道均方差平均）。每区域均色四舍五入渲染；自动阈值/深度停止四叉树；点击叶节点可再细分、合并父区（含其余后代）、撤销。重建MSE按叶面积加权，计算舍入色实际误差而非仅方差。新源重置编辑历史。SVG矩形输出，可选择边线；显示选中框不导出，不声称是压缩编码器。
## 核实参照及需求
- [Approximate Compression – Enhancing Compressibility Through Data Approximation](https://people.ece.umn.edu/users/jsartori/papers/estimedia17.pdf)：实际区域方差与四叉树细分研究需求。
- [Quadtree image compression](https://blog.jverkamp.com/2014/05/28/quadtree-image-compression/)：图像递归区域编辑和均/中位统计思路，独立实现。
- [MDN Pixel manipulation](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Pixel_manipulation_with_canvas)：本地画布像素读写与RGBA。
## 迭代
V0 统计、自动/手动细分合并、全像素覆盖及实际舍入重建误差单测；V1 原图与SVG并排；V2 点击区域、阈值/深度、上传白底适配/导出；V3 实浏览拆分/合并/撤销及无效阈值、本地自造透明PNG、实际SVG XML检查覆盖、移动离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。

V0.1.1 独审发现原生本地文件控件在320px横向溢出；约束label与文件输入内在宽度，增加长文件名换行，新增320宽长文件名上传截图并重跑所有交互。
