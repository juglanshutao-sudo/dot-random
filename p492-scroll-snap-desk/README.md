# 原生滚动停靠台 P492 v0.1.0
打开 index.html，无网络。实际横向相册、卡片列表、步骤面板常使用 CSS Scroll Snap，而 mandatory/proximity 可能因引擎和滚动操作产生不同停靠；这里通过真实水平滚动和读数展示，而不编写假的吸附函数。
已核实：[CSS Scroll Snap Module Level 1](https://www.w3.org/TR/css-scroll-snap-1/)；[MDN scroll-snap-type](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-snap-type)；[MDN scroll-snap-align](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-snap-align)；[MDN scroll-padding-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-padding-inline-start)。范围：水平LTR，固定6张128px卡、16px gap、轨道左右12px padding，align=start，snap-stop:normal，容器请求宽180–420实际受可用宽限制，scroll-padding-inline-start 0–24px，inline mandatory/proximity 或 none。按钮调用原生 scrollTo/scrollBy（不先修改目标为理论停靠点），滚动时真实读 scrollLeft、scrollWidth−clientWidth 最大值、卡片 rect 实际内容起点及实际CSS模式；理论候选为卡片起点减padding并夹紧最大值，最后候选可重复。滚动事件持续更新，真正停止后的读数需等待原生滚动结束。mandatory 在本实验可达候选停靠；proximity 的触发阈值及选位不是固定规则，不能根据此端口把滚动策略推广到所有设备。无跨引擎一致性或平滑动画保证。
V0 先写几何夹紧、nearest距离及非法域Node单测，缺模型失败；V1参考几何算法+域验证通过；V2 Chromium 双宽2×3模式×3请求宽×3padding×5目标=270实际scrollTo请求，分别核对实际边界、mandatory最终候选、none请求夹紧、proximity只报告实测；另每宽三模式真实Playwright鼠标横轮滚动，持续探测稳定（至少0.4s、5次不变）6次；UI手动按钮、失效请求、无横向页面溢出及截图；V3读取135记录+6轮事件独立几何复算。作者自测不是独评。
实际归档统计：
    none at candidate / total 15 45
    mandatory at candidate / total 45 45
    proximity at candidate / total 44 45
    wheel 1440 none 0 -> 190
    wheel 1440 mandatory 0 -> 144
    wheel 1440 proximity 0 -> 144
    wheel 320 none 0 -> 190
    wheel 320 mandatory 0 -> 144
    wheel 320 proximity 0 -> 144
    135 archived scroll requests and 6 physical wheel stable outcomes independently checked PASS

复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。

发布复验记录：首次批量复验与独立浏览器运行同时进行时，真实滚轮停稳轮询3秒超时。仅扩展轮询等待总上限到15秒，仍要求连续5次稳定与全部原有断言；保留原始失败日志，单独复跑。作品入口和实际交互不变。
