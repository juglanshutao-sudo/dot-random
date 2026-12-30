# P58 视口透尺
独立 index.html，填写 SVG viewport 长宽、绝对单位、viewBox 原点与尺寸、preserveAspectRatio 和观察点。计算 CSS 像素、声明毫米、仿射 sx/sy、tx/ty、映射点；渲染自创图形，支持安全生成 SVG 下载，不导入不可信的文件、不处理脚本。观察点仅判定坐标位于 viewport，不断言所有图形完整可见。生成 SVG 的毫米为 CSS 规范声明，并非实测设备；不模拟父 CSS、百分比、滤镜与外部资源。
## 公开需求与参照
- [MDN viewBox](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/viewBox)：实际嵌入时用户矩形与 viewport 的映射，非同一坐标；公开开发需求。
- [MDN preserveAspectRatio](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)：meet、slice、none 及对齐。
- [W3C SVG2 coordinates](https://www.w3.org/TR/SVG/latest/coords.html)：坐标变换与 CSS 长度。
- [W3C SVG2](https://www.w3.org/TR/SVG/single-page.html)：CSS 1in=96px 的声明关系。
## 迭代记录
V0：单位关系、三种比例模式，首轮测试 evidence/v0-unit.txt。
V1：原点、对齐、观察点、输入边界、纯数值生成安全 SVG；evidence/v1-unit.txt。
V2：双栏交互、原生嵌套 SVG 与观察点、显示数学结果、下载。
V3：真实 Chromium 用 native getScreenCTM 验证三套映射；实际 XML 下载与手机窄屏。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。
