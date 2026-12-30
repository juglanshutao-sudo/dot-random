# P60 像素量尺
离线双击 index.html。支持分辨率/对角线、分辨率/PPI、分辨率/有效宽高、比例/对角线/目标 PPI 四种反推模式；第四种四舍五入像素。原生像素保持整数（1–65536），对角 0.1–500 英寸、PPI 1–10000 范围内输入；物理宽高模式横纵 PPI 独立，差异 >0.5% 提示。像素比化简、两轴像素间距、系统缩放估算逻辑空间和 100 逻辑像素块。图形同比例比较当前面板与 24 英寸 FHD 参考，图示不是实际尺。实际 DPI/OS 窗口、DPR、浏览器缩放、物理有效尺寸与厂商标称可能不同，不检测当前设备或更改设置。
## 真实需求及参照
- [Microsoft DPI and device-independent pixels](https://learn.microsoft.com/en-us/windows/win32/learnwin32/dpi-and-device-independent-pixels)：屏幕分辨率、物理面板和逻辑 DPI 的区别，真实跨 DPI 布局需求。
- [MDN devicePixelRatio](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio)：物理/逻辑像素与页面缩放的区分，此处仅模拟固定比例。
- [Apple Studio Display 技术规格](https://www.apple.com/studio-display/specs/)：27in、5120×2880、标称218 PPI 数学交叉校验，不等于实测。
- [W3C CSS Values](https://www.w3.org/TR/css3-values/)：逻辑像素与实际物理单位并非同义。
## 迭代记录
V0：平方和几何、PPI/对角线互算，evidence/v0-unit.txt。
V1：实际宽高、非方像素、比例+PPI 估算、缩放、已知规格交叉校验与非法边界，evidence/v1-unit.txt。
V2：条件控件、双面板同比例画框、逻辑像素示意、报告。
V3：实际 Chromium 更换模式、真实 JSON 下载、无效清空与移动端检查。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。
