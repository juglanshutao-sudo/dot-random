# P393 粘性滚动实验台
固定纵向scrollport220、前60、包含块300、sticky40、后200。只有top inset，比较visible/clip与hidden创建滚动机制差异；外层实际scrollTop且bbox测量，非通用CSS布局。含包含块底边限制。
## 核实资料/需求
- [MDN position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position)：常见 sticky 不生效及祖先滚动机制。
- [CSS Positioned Layout](https://www.w3.org/TR/css-position/)：sticky view rectangle及包含块限制。
- [MDN overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow)：hidden/clip差异。
## V0–V3
V0红测、V1有限位置模型、V2实际滚动交互、V3 36原生DOM case与离线桌面移动。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
