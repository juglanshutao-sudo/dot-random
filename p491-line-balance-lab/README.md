# 标题行宽显微镜 P491 v0.1.0
打开 index.html，无网络。实际网页标题、卡片短文本和段落排版可使用 CSS text-wrap:balance/pretty；普通wrap可能产生行宽不均或短末行，真实引擎的断行优化不等同审美或语义质量。这个小型可复现实验测量其几何差异，不以模拟排字代替浏览器。
已核实：[CSS Text Level 4 工作草案 text-wrap-style](https://www.w3.org/TR/css-text-4/#text-wrap-style)；[MDN text-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap)；[MDN Range getClientRects](https://developer.mozilla.org/en-US/docs/Web/API/Range/getClientRects)；[MDN overflow-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-wrap)。限定短标题/单段、1–160 BMP限定中英文数字与常见标点、不含首尾空白/换行、LTR，显式宽140–480px、字号18–28、固定1.5行高、两泛型字体组（实际字体可能回退）、word-break/overflow-wrap正常、无自动连字 hyphens:none、字号400、文本非justify。逐非空白字符Range实际矩形，以矩形垂直中心/行高分配行；行宽为一行该些矩形横向包络（含内部空格、不计边缘空白），不是字形墨迹像素。行数由DOM高度/行高取得，方差为所有行宽的总体方差px²，末行比例=末行宽/容器宽，溢出=max(0,-左边,右边-宽)，>0.5px累计次数。
探索：12原创合成文本（6英/6中文，含短长、长词不自动切、标点和数字）×4宽（160/220/300/420）×2泛型字体组×2字号（18/24）=192条件；每条件3种原生 text-wrap，Chromium 双宽实际测量1152布局。归档192条件576原生矩形序列，SHA核对、独立Python每项行归属、宽度、方差、末行比例、溢出与合计复算。下面列为 策略 / 条件数 / 平均行宽方差(px²) / 平均末行比例 / 平均行数 / 溢出>0.5px计数：
    wrap 192 4525.8815 0.551 2.3594 8
    balance 192 848.2079 0.6998 2.3594 8
    pretty 192 3737.8118 0.5702 2.3594 8
    balance variance vs wrap lower/equal/higher 94 96 2
    pretty variance vs wrap lower/equal/higher 25 167 0
    192 archived conditions, 576 actual Range layouts and metrics independently reconstructed PASS

以上仅固定构造文本、Chrome版本及其当下字体回退和阈值，不推广所有语言、字体、引擎、不评判审美、速度或真实阅读体验。
V0：先写Range分桶/方差/边界及非法域Node测试缺模型失败；V1实现配置、行指标和固定样本；V2真实两宽、全部原生布局与Python独立复算、非法编辑清旧、极短宽长词溢出、最大160中文字符，真实截图及无页面横溢；V3保存原始逐字符Range记录gzip+解压SHA、独立重构并统计。作者测试不是独立评审。
复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
