# P663 梯度方向台 v0.1.0
需求：工业视觉边缘法线测量有角度偏差，3×3 Sobel 与 Scharr 在非轴向及噪声下的精度应以已知真值检验；不声称感知或性能。
实际检索参考：
- https://docs.opencv.org/4.10.0/d2/d2c/tutorial_sobel_derivatives.html — 3×3 Sobel、Scharr权重
- https://docs.opencv.org/4.13.0/d4/d86/group__imgproc__filter.html — 正规化及一阶导
- https://dblp.dagstuhl.de/rec/phd/dnb/Scharr00.html — Scharr原学位论文索引
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.correlate.html — 独立二维相关校验
原创40×40连续 tanh 台阶：法线y向下，角度0/15/20/30/45/60/75/90，宽度.6/1.5，噪声幅0/2/8均匀，种子7/19。未转8位（原始浮点），显示灰图仅作预览。归一 Sobel/8及Scharr/32，图外边不统计，共同固定 |d|≤1.5 内带；有向梯度误差0..180°，零梯度<1e−9 排除，P95最近秩。仅有限合成，不证明一般效果。
V0 核心缺失红测；V1 轴向及斜向测试；V2 96组全部逐像素独立SciPy相关、角度/均值/P95/最大误差重算，最大梯度差2.84e−14。Scharr平均误差更低/更高/相同：噪声0为20/0/12，噪声2为20/12/0，噪声8为5/27/0；明确噪声时不一定更好。gzip原始数组及未压缩SHA。V3 1440/320实际24配置、宽度/种子、CSV、清陈旧/no overflow。
复现 node test.cjs; node generate.cjs >/tmp/p663-raw.json; gzip -c /tmp/p663-raw.json > evidence/raw.json.gz; sha256sum /tmp/p663-raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
