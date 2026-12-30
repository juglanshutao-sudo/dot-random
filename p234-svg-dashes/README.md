# P234 虚线节拍尺
开放单直线、两段直角路径，长度20–600用户单位，dasharray最多8整数0–100或none，dashoffset±1000整数。奇数列表复制，全0实线，负偏移模周期归一。理论划线半开区间；不计算端帽和折角面积。SVG真实path stroke、getTotalLength、isPointInStroke中心线采样（离开边界/折角）。不导入或执行外部SVG、不支持单位百分比/pathLength/多子路径。
## 需求与核实参照
- [SVG2 painting dash algorithm](https://www.w3.org/TR/SVG2/painting.html#StrokeDashing)：真实奇数列表、offset及全0规则。
- [MDN stroke-dasharray](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-dasharray)：实际SVG样式编辑需求。
- [SVG2 GeometryElement](https://www.w3.org/TR/SVG2/types.html#InterfaceSVGGeometryElement)：浏览器路径几何与命中API。
## V0–V3
V0先写五组失败测试；V1理论周期及区间；V2真实SVG与弧长条对照；V3实Chrome长度与中心线命中对照、奇数及负offset、全0和非法、双宽离线。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。

V2首测 hidden 祖先导致 isPointInStroke 全假；保留实测失败日志，改为挂载可见后测量。
