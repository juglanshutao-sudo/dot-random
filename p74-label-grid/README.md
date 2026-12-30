# P74 标签拼版尺
为原创编号标签预演物理尺寸（非页面排序/印页清单）。纸张、标签尺寸、左右对称边距、上下对称边距、间隔和行列可调。所有 mm 输入按0.01 mm 整数精确运算，无浮点边界误报。≤500个标签。排列从左上开始，标签不足边距与超出纸张都标红；SVG出纸部分会被纸张剪裁，数量仍完整显示；只有通过设定边距才可下载。容量按独立行列最大值计算，不代表能一次导出超过500个标签。生成 SVG 使用 width/height=mm 与同数值 viewBox，纯原创 TAG-编号，笔画内缩。实际打印机边距、走纸、页面缩放、裁切等均需实际校准。无物理打印。
## 核实依据与公开需求
- [Avery 打印机设置](https://www.avery.com/help/article/recommended-printer-settings-specific-printer-settings)：标签对齐要求页面尺寸符合标签纸、100%实际尺寸、媒介设置。
- [W3C CSS Paged Media](https://www.w3.org/TR/css-page-3/)：纸张及页面边框、边距，模型区分纸张与内容安全区。
- [W3C SVG 2 coords](https://www.w3.org/TR/SVG2/coords.html)：viewport/viewBox 坐标转换，用明确物理单位和等比例用户坐标导出。
## V0–V3
V0 先写边界、A4和输出测试；V1 精确mm整数模型和覆盖边界；V2 SVG导出、越界与失效态、容量统计；V3 Chromium实际输入/导出XML检查/手机截图/无网络。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
