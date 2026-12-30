# 原生折叠组观察台 P554 v0.1.0
 实际前端 FAQ、课程笔记、设备面板需要展开/折叠或互斥手风琴。原生 details 与 name 可直接实现互斥而不是手写 click 状态机。核实：[MDN summary](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/summary) 的原生标志和交互；[MDN exclusive accordions](https://developer.mozilla.org/en-US/blog/html-details-exclusive-accordions/) 对同名互斥与不同模式实际需求；[Chrome Developers modern HTML](https://developer.chrome.com/docs/modern-web-guidance/guides/html/html?hl=en) 原生 accordion 和注意事项。打开 index.html 无网络。
 三组真实 HTML：A无name独立可多开，B为bench、C为other，互斥仅发生同名组。支持真实 pointer、Enter、Space，显示原生 open 布尔值和展开计数。浏览器自己执行互斥，JS只读取观察；重置显式关闭，原生 toggle 事件异步且可能合并，日志最多16，不存输入值。没有检测不同OS/辅助技术树或旧浏览器支持；不把当前实测推广完整无障碍性。
 V0 预先写日志/分类测试缺模块失败；V1 Node通过、原生 details 实现；V2 1440与320各12步真实指针、Tab及键盘Enter/Space，A可三开、B/C分别单开并跨组并存、再次关闭和重置、清空日志，无溢出，24原始记录及双宽截图通过；V3 Python独立从原生 open flags 重建预期具体状态、分组不变量和日志上限。作者测试非独评。
 复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
