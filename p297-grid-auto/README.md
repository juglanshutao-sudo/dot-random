# P297 网格伸缩试验台
离线教学；有限 definite width / repeat(auto-fit/auto-fill,minmax(Mpx,1fr))；grid auto-flow row、等宽普通单列元素，支持零元素、换行、最小列溢出；不处理跨列、内在尺寸、其他轨道。计算缩略示意及实际原生 CSS 轨道像素对照。
## 核实需求与参照
- [CSS Grid Level 2](https://www.w3.org/TR/css-grid/)：规范空轨道及间隙折叠。
- [MDN repeat](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/repeat)：自适应列语法与重复计数。
- [MDN grid-template-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-columns)：常见响应式布局示例需求与minmax。
## V0–V3
V0失败先验，V1计算模型/边界；V2双原生网格与缩略对比；V3 Chromium 六组真布局核验及双宽、空值与过期控制。复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
