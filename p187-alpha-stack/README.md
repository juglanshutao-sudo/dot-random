# P187 叠色透镜
双直通 RGBA 层采用普通 Porter-Duff source-over，直接在sRGB编码通道计算，不采用线性光。Alpha=0输出透明黑；顺序交换并列、最后叠加在白/黑不透明底色。棋盘格仅展示。两组#RRGGBB、alpha十进制0–1，非完整CSS解析，无外部图像读取、无混合模式/WCAG声称。显示近似、不以显示值作为后续计算输入。
## 需求与核实参照
- [W3C Compositing and Blending 1](https://www.w3.org/TR/compositing-1/)：普通source-over公式及不透明背景特例。
- [CSS Color 4](https://www.w3.org/TR/css-color-4/)：颜色空间、sRGB与alpha等；不同通道空间不能混为一谈。
- [WHATWG Canvas compositing](https://html.spec.whatwg.org/multipage/canvas.html#compositing)：网页绘制的实际合成顺序和预乘alpha边界；适合设计者诊断。
## V0–V3
V0 五组源/透明/次序/非法测试先行；V1 直通合成函数；V2 顺序并列及黑白底预览；V3 实Chrome交换、透明/错误、离线双屏。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
