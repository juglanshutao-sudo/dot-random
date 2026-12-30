# P123 网格占位尺
教学型显式CSS Grid检查：行/列1–12、gap 0–40 px，项目≤40，输入 ID,row,col,rowSpan,colSpan，每位1–24整数，ID为安全ASCII字母开头后字母数字_号-号且唯一。半开网格线区间 [start,start+span)，逐格检查重叠与越界；任何不满足显式网格约束的项禁止导出，越界项整体不计占位/不绘入，独立报告。CSS Grid规范允许重叠/隐式轨道，此工具选择不允许。预览实际CSS Grid，格线背景和内滚最小宽度仅用于展示。CSS输出 .grid-demo > .item-ID 指定起止线，不执行任意HTML/JS/CSS，不做自动放置/RTL/复杂轨道样式。
## 需求及依据
- [W3C CSS Grid Layout 1](https://www.w3.org/TR/css-grid-1/) 显式网格、线坐标及越界隐式网格。
- [MDN line-based placement](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Line-based_placement) 线号、span与跨格。
- [MDN grid-template-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-columns) 显式轨道与repeat/minmax。
## V0–V3
V0 单测覆盖边界/冲突/非法ID；V1占用语义和CSS输出；V2实际Grid预演、冲突/越界诊断、导出闸门；V3 Chromium读取实际computed-style与导出/错误/手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
