# P249 响应式斜率尺
两个视口宽（240–3840整数，严格增序）和目标尺寸（1–512px）导出线性斜率、截距及CSS clamp；增序、降序、常量均可。min/max按尺寸排序，实际边界外裁剪。真实空白iframe五视口computed font-size对照，数值输出10位小数生成CSS；实际CSS浮点/显示舍入可能略差。不是完整布局计算、容器查询或无障碍保证；px字号须另测用户缩放。
## 需求与核实参照
- [CSS Values 4 clamp](https://www.w3.org/TR/css-values-4/#funcdef-clamp)：min/preferred/max及视口长度。
- [MDN clamp](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/clamp)：实际响应式CSS文字/宽度运用。
- [WCAG Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)：真实字号可缩放需求，px演示并非合规认证。
## V0–V3
V0五组先写失败测试；V1线性模型；V2实际空白iframe视口测量、可视曲线；V3真实Chrome五宽比较、反向/固定、非法、1440/320离线。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。

V2首测未刷新frame视口，computed字号一直16；保留实测失败证据，强制布局并读取innerWidth后再比对。
