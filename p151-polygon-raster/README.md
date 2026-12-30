# 像素填充观察站 P151
双击 index.html。40×32二值单轮廓栅格。凸五边、凹L、凹U（含水平边退化），16种子31–46确定性旋转平移并量化为1/4像素整数，共48对。每像素中心(4x+2,4y+2)；水平边忽略，纵坐标[ymin,ymax)，交点严格在射线右方才翻转，排序整数分式交点以交叉乘积，扫描跨度[left,right)用 ceil((num−2den)/(4den)) 转换到整数列。边界左含右不含、顶点只按半开规则。既定规模整数乘积安全，非任意浮点输入。
## 实验
可证伪：两输出逐像素相同、逐行访问边更少。每试次真实差异、填充数、边访问、交点计算、排序比较（显式确定性插入排序）、扫描写入；原始整数顶点保存在JSON/CSV。操作类型不同，不当耗时。单轮廓无自交或孔，不比较抗锯齿/渲染性能。
## 核实参考与需求
- [WR Franklin PNPOLY](https://www.wrfranklin.org/Research/Short_Notes/pnpoly.html)：半开边界归类与顶点交叉。
- [UIC Computer Graphics Polygon Filling](https://www.cs.uic.edu/~jbell/CourseNotes/ComputerGraphics/PolygonFilling.html)：真实课堂扫描线填充/边界难点；只采用本实验半开约定。
- [Brown Polygon-Filling Algorithm](https://cs.brown.edu/stc/summer/2ViewRender/2ViewRender_23.html)：奇偶规则排序跨度与特殊边。
- [W3C SVG2 painting](https://www.w3.org/TR/SVG/latest/painting.html)：工程even-odd语义（此处自行声明像素边界）。
## 迭代
V0 两核心算法、边界落点及负坐标裁切、全部实验Node测试；V1 四视图；V2 原始轮廓、计数及CSV；V3 Chromium真实导出48组顶点和每值核验、空/零种子和双屏离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。

V3首次跨运行时检查发现内建 Array.sort 的比较器调用次数不一致。本版显式插入排序计数，保留 failure 日志并重跑Node/Chromium。像素及交点算法不变。
