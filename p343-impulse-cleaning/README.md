# 脉冲噪声净化
4原创16×16灰阶图（平场、阶跃、细十字、渐变）×3种子×0/.05/.15/.35污染概率，共48。每像素固定两个LCG随机数决定污染与独立黑白等概率；源无0/255，mask确为改变像素。同一噪声输入3×3中值、浮点均值（两法边界复制），真实MSE、真值高梯度（≥40）水平/纵向像素对有符号差误差MSE，空集合null。不强称边缘全保留或任何照片结论；可证伪假设中值所有组MSE≤均值。展示8bit；原始全精度数据gzip+解压SHA，CSV9位，node generate_data.cjs复现，python verify_raw.py独立逐像素及指标。
- [NCBI教材非线性滤波](https://www.ncbi.nlm.nih.gov/books/NBK546156/)
- [scikit-image公开rank filters示例](https://scikit-image.org/docs/stable/auto_examples/applications/plot_rank_filters.html)
- [Dartmouth Image Processing 教材](https://www.cs.dartmouth.edu/farid/downloads/tutorials/fip.pdf#page=60)
V0先红；V1实现与独立指标；V2四图/CSV；V3双宽48真实选择导出。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
