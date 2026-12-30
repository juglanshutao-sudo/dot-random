# P361 逻辑坐标换向板
固定父220×180、子60×40，绝对定位，仅两个logical start inset和对应margin，方向继承，normal text orientation。计算六种书写模式组合与DOM矩形相对像素。限定非通用CSS布局。
## 核实参考/需求
- [MDN writing-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/writing-mode)：实际多语言方向布局。
- [MDN inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/inset-inline-start)：逻辑偏移映射。
- [MDN margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-inline-start)：实际逻辑留白映射。
## V0–V3
V0红测、V1轴映射、V2实际CSS位置、V3全组合18场景Chrome两宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
