# 像素缩影
24×24源像素是解析连续纹理的真实单元平均（常数、正弦乘积、棋盘符号乘积）；目标8/9/13平方格的同函数真实平均作oracle。最近邻取目标中心所落源格，边界平局选右/下。面积加权假设源格内值均匀，对实际重叠面积求和。整数对齐8时必精确（浮点误差）；非整数比例有源格内结构误差。24组真实逐像素数组、MSE，独立Python sinc、周期三角原函数精确有理数、整数面积重叠复核。比较阈值1e−12。画面显示8bit但比较浮点值。可证伪假设：面积法MSE每组不高于最近邻；不推广视觉偏好/真实图像。raw由 node generate_data.cjs，python verify_raw.py复核。
- [OpenCV公开缩图需求、INTER_AREA](https://opencv.org/resizing-and-rescaling-images-with-opencv/)
- [scikit-image resize_local_mean API](https://scikit-image.org/docs/stable/api/skimage.transform.html)
- [Pillow resampling filters](https://pillow.readthedocs.io/en/stable/handbook/concepts.html)
V0红；V1模型、积分及独立oracle；V2多图/CSV；V3双宽24项实测与CSV一致。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
CSV MSE保留12位小数以统一浏览器/Node三角函数末位舍入；原始JSON完整精度。
