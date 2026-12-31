# P647 灰阶分布实验 v0.1.0
需求：合成低对比/离群/噪声图在全局增强时，直方图、对比统计和截断信息能够量化，但不以单指标冒充感知质量。
实际检索参考：
- https://scikit-image.org/docs/stable/auto_examples/color_exposure/plot_equalize.html — 两算法实用比较、局限
- https://scikit-image.org/docs/stable/user_guide/transforming_image_data.html — CDF及百分位截断
- https://scikit-image.org/docs/stable/api/skimage.exposure — 灰度直方图和拉伸定义
原创5种合成图（窄动态梯度、离群亮暗点、双峰、暗底噪声、恒灰），32/64方格，两端百分位2/5/10。均衡用精确8位离散CDF−CDFmin归一，最近秩百分位拉伸，两者四舍五入至8位，退化分母零保原图。像素直方图同y比例，灰度标准差、离散熵、跨度、非空级、0/255总数及拉伸严格区间外计数。均衡不保证输出直方图均匀、熵增加或视觉优越。
V0 模块缺失红测；V1 恒灰/双色/维度校验；V2 30组各算法76800像素独立 Python 排序二分 CDF、精确整数四舍五入、NumPy histogram/std/entropy 等逐项核对，实际全部像素一致、指标最大差0。例如64图2%双峰均衡sd78.14→76.82、拉伸118.47；暗底熵4.7247→4.7106（均衡）/4.6574（拉伸）。真实原始数据gzip及未压缩SHA。V3 1440/320 Chromium各30配置、恒灰一致、CSV、清陈旧/no overflow。
复现 node test.cjs; node generate.cjs > /tmp/p647-raw.json; gzip -c /tmp/p647-raw.json > evidence/raw.json.gz; sha256sum /tmp/p647-raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
