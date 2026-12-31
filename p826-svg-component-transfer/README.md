# SVG分量传递像素标定台 P826 v0.1.0

查重：P698已含 primitiveUnits 与feOffset，改为不同机制的分量传递。实际色阶/阈值和亮度校准需要区分 table 插值与 discrete 阶跃；P794 为多通道线性矩阵，本项为单通道分段函数。

table 在表采样点间线性插值；discrete 以等分区间选择表值；linear 使用 slope 与 intercept。显式 sRGB，仅 R 变化，G/B/A identity。测试未滤源像素与滤后实际核心像素，独立计算误差允许2色阶。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComponentTransfer
- https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncR
- https://www.w3.org/TR/filter-effects-1/#feComponentTransferElement

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开需求：feComponentTransfer tableValues 如何转换颜色](https://stackoverflow.com/questions/43671578/how-to-use-tablevalues-in-fecomponenttransfer-type-table)及[离散分量转换与颜色空间问题](https://stackoverflow.com/questions/41528643/discrete-values-0-1-from-grayscale)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 12 条实际记录，2 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
显式sRGB，未滤参考RGB精确匹配原色；独立Python对五输入R计算 table分段插值/discrete区间/linear仿射逐像素核验（全通道误差≤2），保存全RGB原始数据。

|类型|色板|五色实际 R|独立预期 R|
|---|---|---|---|
|table|0|[0, 32, 64, 160, 255]|[0, 32, 64, 160, 255]|
|table|1|[255, 223, 190, 94, 0]|[255, 223, 190, 94, 0]|
|discrete|0|[0, 0, 63, 255, 255]|[0, 0, 64, 255, 255]|
|discrete|1|[255, 255, 191, 0, 0]|[255, 255, 191, 0, 0]|
|linear|0|[51, 89, 127, 166, 204]|[51, 89, 128, 166, 204]|
|linear|1|[204, 165, 127, 88, 51]|[204, 166, 127, 89, 51]|

