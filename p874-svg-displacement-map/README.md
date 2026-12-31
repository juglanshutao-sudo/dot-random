# SVG位移图像坐标标定台 P874 v0.1.0

位移滤镜使用输入像素采样坐标，容易把位移方向理解反；P698 feOffset显式平移、P842形态学与P858合成不同，本项使用 map 通道值与 scale 决定采样偏移。

目标像素取原图坐标 x+scale*(Cx−0.5), y+scale*(Cy−0.5)，所以视觉移动反向。只测纯色 map 极值、偶数 scale、无边界裁切的整数位移；真正透明截图全 RGBA 核验。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap
- https://www.w3.org/TR/filter-effects-1/#feDisplacementMapElement
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xChannelSelector

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：通过 feDisplacementMap map 通道对图形部分进行位移](https://stackoverflow.com/questions/57240740/fedisplacementmap-on-generated-rectangle-not-working)及[通道含义的澄清](https://stackoverflow.com/questions/58318395/displacement-map-filter-not-working-on-rotated-object)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 36 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
36×230×120=993600实际全 RGBA 像素与整数位移矩形几何独立核验，每通道最大1色阶容差。红/绿/黄输入对应R/G极值与RG/GR两通道设置，scale 0/8/16，符号根据源采样的反向计算，未使用 feOffset 代替。
