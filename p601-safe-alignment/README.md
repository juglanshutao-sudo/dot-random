# 安全对齐观察台 P601 v0.1.0
 实际需求：当卡片内容宽于容器时，center/end可能使inline-start内容不可见；safe/unsafe alignment 明确处理溢出对齐策略。核实：[MDN justify-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/justify-content)；[MDN CSS box alignment overview](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_alignment/Overview)；[MDN align-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/align-content)。打开 index.html 离线。
 原生 flex（flex:none）与grid单固定轨道，容器140px，子宽80/140/220，LTR，无padding/border且overflow:hidden。safe center/end vs unsafe center/end，真实子盒rect相对父x和起末剪裁几何。剩余140−w；不溢出按center/2或end全部，safe负剩余回落start=0，unsafe仍按期望。safe不保证整盒显示，仍可能末端裁切；仅此水平单盒几何，不推广跨书写模式/可滚容器/其他对齐方式和浏览器。输入实时刷新。
 V0先写解析位置和域Node测试缺模块失败；V1模型通过；V2两宽各24，原生48真实布局、computed属性、rect与裁剪量精确匹配，真实截图无页面溢出；V3 Python独立读取全部原始几何，复算起末剪裁及unsafe起始裁剪状态。作者测试非独评。不同其它布局项目，重点在safe回落策略与起始数据丢失。
 复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
