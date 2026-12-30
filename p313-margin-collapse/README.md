# P313 边距折叠观察站
普通块兄弟：max positive + min negative。直接兄弟flow-root仍外部折叠，固定100px块、边距-80..80，独立BFC包裹分别容纳边距不折叠；插入2px非空有边框区间距离=a+b+2。明确非父子、空块或清除浮动模型。真实边框盒有符号距离对照。
## 核实参照和需求
- [CSS2 box model](https://www.w3.org/Style/css2-updates/css2/box.html)：规范正负边距折叠。
- [MDN Mastering margin collapsing](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Margin_collapsing)：常见布局困惑。
- [MDN Block formatting context](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Display/Block_formatting_context)：隔离父子边距和BFC。
## V0–V3
V0失败测试；V1数学限定，V2真DOM四模式，V3边界原生实测28个距离及移动端、空值清除。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
