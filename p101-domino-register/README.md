# 骨牌档案馆 P101
双击 index.html。Dominosa 规则，覆盖相邻两格并用完所有无序组合点数各一次。区别于曼哈顿装箱：骨牌类型固定库存，是格点+类型双重精确覆盖。原创四关确定性生成并枚举唯一。提示检查当前配置是否可完成，可反悔。
## 参照
- [Simon Tatham Dominosa](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/java/dominosa.html)：规则与无序点数。
- [Creighton puzzle teaching module](https://bluebox.creighton.edu/demo/modules/en-puzzles/pages/dominosa.php)：真实高校模块改编需求。
- [Set Side B Dominosa tips](https://setsideb.com/introducing-simon-tathams-puzzles-tips-on-dominosa/)：格和骨牌类型是两个推理维度。
## 迭代
V0 精确覆盖枚举、生成及Node测试；V1 数字格、库存；V2 添加/拆除、检查死路与撤销；V3 Chromium四关实际覆盖并核对库存、撤销及移动端。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。日志截图 evidence。
