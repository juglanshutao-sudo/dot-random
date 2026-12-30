# 积木构图室 P72
双击 index.html。通过固定8×8编辑网格和8个高度层放置、染色、移除；预览旋转，撤销编辑，SVG 导出预览图（不含编辑数据）。支持悬空，无物理约束。观察方向旋转但网格坐标不旋转。
## 原理及参照
- [Bharat Skills CITS Engineering Drawing](https://www.bharatskills.gov.in/pdf/E_Books/CITS/ED/English/Engineering%20Drawing%20%28Mechanical%29.pdf)：等距三轴等比例图形。
- [W3C SVG2 Rendering Model](https://www.w3.org/TR/SVG2/render.html)：SVG 后绘制的图形覆盖前面的图形。
- [MDN polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)：SVG 多边形点坐标。
对单位轴网格立方体，相机沿旋转后(+1,+1,+1)方向；朝向相机的三个面中，直接相邻立方体遮住的面省略；按x+y+z从远到近绘制。两坐标轴相反方向分离的单位立方体不能有正面积投影重叠；因此深度求和可排序。边界共享可能有细描边。不是通用三维引擎。
## 迭代与复现
V0 投影及可见面计算（单测记录 evidence/v0-test.txt）；V1 编辑网格及预览样式；V2 分层操作、染色、旋转、撤销、SVG；V3 node --test test.cjs / python build.py / CHROME_BIN=<Chromium executable> python browser_test.py 真实浏览器操作与 SVG XML 核对、桌面和移动截图。作者测试待独审。
