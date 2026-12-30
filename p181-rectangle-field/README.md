# 田域分格 P181
四个原创固定种子关卡，桌面及触屏两角选择，合法区域、撤销、移除、带当前局面约束提示。每个矩形恰含一个数字且面积相等，覆盖全部。
## 参照和需求
- [Nikoli 原创规则](https://www.nikoli.co.jp/en/puzzles/shikaku/)：面积与乘法的推理玩法。
- [Simon Tatham Rectangles](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/rect.html)：真实公开浏览器玩法支持角落选矩形，证明已有需求。
- [Creighton University 交互教学](https://bluebox.creighton.edu/demo/modules/en-puzzles/pages/rect.php)：面积分割需求及规则。
所有关卡由独立 LCG 递归分割产生，再枚举合法矩形精确覆盖仅保留唯一解，未复制参考关卡。未声称只需局部逻辑、不猜测即可人力完成。V0 先测求解/重叠红，V1 生成和精确覆盖，V2 两角/移除/提示，V3 浏览器两宽实际全关。复现 node --test test.cjs；python build.py；CHROME_BIN=/path/to/chromium python browser_test.py。双击 index.html 离线。
