# 花押印局 P40
离线双击 index.html。角度/半径比例编辑扇区多边形，3–16 次旋转、镜像、增减顶点、撤销、3款原创配色、正方重复及可编辑SVG。拖顶点支持指针，键盘 Enter 选择后输入比例。Cₙ 是 n 个旋转；Dₙ 使用半扇区、n 个旋转的正反射组合。自交多边形按 SVG 非零环绕填充，而非布料裁切CAD。
## 实际迭代
- V0 极坐标扇区映射与 C/D 变换，Node 验证旋转/镜像次数、角投影及 SVG 结构。
- V1 原创三组轮廓和色板，改变群阶、镜像和行列重复产生真正多边形变换而不只是换色。
- V2 交互拖拽、手动坐标、增删顶点、撤销、颜色控制。
- V3 自包含 HTML 打包，Chromium 实测编辑、切换 D/C、导出 SVG 解析与手机布局，证据 evidence/（作者自测）。
## 来源及实际需求证据
- [Inkscape tiling tool](https://wiki.inkscape.org/wiki/Tiling_tool) 明确提出编辑一个图块实时更新其它图块、旋转与镜像：是公开工作流需求，本项目聚焦可拖动扇区与可复用 SVG，不声称完整替代。
- [MDN SVG pattern](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/pattern) 解释重复坐标；这里直接输出平移后的实体以便矢量编辑器编辑。
- [MDN patternTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternTransform) 说明重复图案变换；借鉴几何概念，没有复制代码。
- [W3C SVG2](https://www.w3.org/TR/SVG/single-page.html) 元素、变换和图案规范。
## 复现
python build.py；node --test test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。

V4 / 0.1.1：独立评审指出旧撤销只撤轮廓及色板，遗漏重复数。撤销快照现包含完整设计、重复数、选中顶点；增加 D7 2×2→撤销→1×1 的真实 UI 复验。
