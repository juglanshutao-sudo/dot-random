# 十六格放映室 P88
双击 index.html。16×16透明像素，8色和橡皮，鼠标/触屏拖动画线，1–12帧，50–2000ms整数独立时长。逐帧空白、复制、删除、撤销，时间戳驱动循环播放。导出当前帧PNG、横排全帧PNG及时序JSON。没有音乐；内存编辑不自动持久化、不提供导入；导出及时保存。
## 参照与真实需求
- [Aseprite frame duration](https://aseprite.org/docs/frame-duration/)：独立帧时长。
- [Aseprite sprite sheet](https://aseprite.org/docs/sprite-sheet/)：实际游戏制作导出工作流。
- [Aseprite community animation importing](https://community.aseprite.org/t/importing-aseprite-animations/8204)：用户真实需求，精灵图与帧位置时长JSON。
- [MDN requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)：时间戳控制而非帧率计数。
## 迭代
V0 状态/时间、直线、复制、原始图样及metadata单测；V1 透明画布和时间轴；V2 拖画、撤销、播放与PNG/JSON；V3 Chromium实际绘画、逐帧时长、循环、PNG像素/透明及JSON验证、双端截图。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。作者验证，待独审。
