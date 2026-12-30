# 缓动反演台 P428 v0.1.0
离线打开 index.html。现实需求：CSS动效的进度与输出不是同一个数值；调试人员需要对照浏览器原生 easing、理解超调与端点。
已核实参照：[W3C CSS Easing 1](https://www.w3.org/TR/css-easing-1/)、[MDN cubic-bezier](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)、[MDN Animation.currentTime](https://developer.mozilla.org/en-US/docs/Web/API/Animation/currentTime)、[Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API)。
限定有限数值，x控制点0–1、y控制点−3–3、输入0–1。64次二分反求 x=输入，计算y；端点直接返回。原生借助暂停WAAPI动画 currentTime 与 transform矩阵取样，输出有超调，演示不对超调钳制。原生近似与数值精确曲线容许0.002差异，不覆盖区间外切线和其他 easing。
V0测试先写缺模型失败，V1数学模型6项，V2真实Chromium80对照样本含反向控制点和极端y，V3双宽UI无效输入与布局截图。无音乐、不测动画性能。
复测 node build.cjs; node model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py。作者测试非独评。
