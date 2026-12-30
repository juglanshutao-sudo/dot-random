# 分栏断点观察站 P425 v0.1.0
离线打开 index.html。文章、卡片的网页多栏排版需要实际检查列填充与不希望图片标题分离的问题。
核实：[W3C CSS Multicol 1](https://www.w3.org/TR/css-multicol/)、[MDN Handling content breaks](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout/Handling_content_breaks)、[MDN column-fill](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-fill)、[MDN break-inside](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/break-inside)。
限定固定520px宽、列2–4、高度60–240整数、内容1–16组三个20px块、ltr水平常规布局、column-gap16、尽量不断组可选，设orphans/widows=1。真实DOM片段矩形与scrollWidth；横向溢出的额外列通过局部滚动查看。只报告有内容正面积片段的列位置、不声称声明列数等于实际，也不保证跨浏览器同样分割。
V0 缺模型前单测红；V1 测试5项和输入限定；V2 两宽144真实组合（含溢出、顺序填充、均衡、avoid、每组片段高度合计60）；V3 实际输入清错和双宽截图。可运行 node build.cjs;node model.test.cjs;CHROME_BIN=/path/chromium python browser_test.py。作者测试不是独评。
