# P217 伸缩余量分配台
简化水平单行Flex，2–3模型项/UI固定3项、px basis、0–100 grow/shrink、min-width:0，无padding/border/gap/margin/自动内容约束。正余量按grow分配，负余量按basis×shrink，原始系数和<1只分配对应比例。若算出负宽则拒绝，因为需min夹紧迭代，不冒充完整flex算法。实际DOM同约束getBoundingClientRect独立对照；图统一比例表示留白或溢出，CSS布局小数舍入可略有差。
## 需求与核实参照
- [W3C CSS Flexbox resolving flexible lengths](https://www.w3.org/TR/css-flexbox-1/#resolve-flexible-lengths)：部分系数和及scaled shrink。
- [MDN flex-grow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-grow)：真实布局作者需求及正余量。
- [MDN flex-shrink](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-shrink)：负余量按基础尺寸加权。
## V0–V3
V0 五组先写测试失败；V1 有限模型；V2 DOM独立实测对照与同尺度图；V3实际Chrome正负余量及不满系数两种符号、无效输入和离线双尺寸。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
