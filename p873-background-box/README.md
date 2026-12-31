# 背景定位与裁切像素尺 P873 v0.1.0

透明边框与内边距下的背景图定位、裁切常混淆；P603 背景混合，本项固定硬边色块区分原点和裁切盒。

origin 定义图像定位原点，clip 限制图像和底色绘制范围。固定不透明实色、透明边框、无平铺、无圆角或变换。全像素测试前设置白色底层，真实像素与独立盒交集计算。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin
- https://developer.mozilla.org/en-US/docs/Web/CSS/background-clip
- https://www.w3.org/TR/css-backgrounds-3/#background-origin

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：background-clip 与 background-origin 是否不同](https://stackoverflow.com/questions/12753900/is-there-any-difference-between-background-clip-and-background-origin)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 36 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
独立模型按三种内缩起点(0,8,24)计算背景图像矩形与裁切盒交集；36×148×108=575424实际RGB像素逐一完全匹配，不使用手绘替代。测试底层白色且隐去其它内容，最终截图恢复正 UI。
