# P791 灰阶匹配台
需求：图像处理教学、参考图灰度分布匹配。P647 比较均衡与百分位拉伸且不涉及目标图；本作以任意指定参考分布和离散并列为重点，仅把均衡作为对照。
- https://people.csail.mit.edu/fredo/comp-photo-book/03-basic-image-processing-and-isp-04-histograms.html — MIT 计算摄影课程直方图指定与逆CDF。
- https://scikit-image.org/docs/stable/auto_examples/color_exposure/plot_histogram_matching.html — 公开参考图匹配教程与实践需求。
- https://www.cl72.org/090imagePLib/books/Gonzales%2CWoods-Digital.Image.Processing.4th.Edition.pdf#page=144 — 数字图像处理教材，直方图指定。
4种源（窄梯度、四色并列、双峰、恒灰），4种参考（均匀、偏亮、双峰、恒灰140），32/64边长，共32有限组合，灰度8bit。均衡采用 round(255 F源)，不作CDFmin修正；匹配用最小 g 满足 F参考(g)≥F源(v)，用精确整数交叉乘避免浮点并列歧义；所有同灰度像素保持同一输出，不分裂并列。q=0仅用于未出现源灰度LUT，取最小参考灰度。比较对同一参考的TV、KS、归一化W1（CDF绝对差和/255）及非空级数。有限数据，不能推断真实图像或感知质量。
V0 缺模型实际红测；V1 并列/常值/单调和所有32组；V2 独立排序/秩和分位逆选择核对每个输出像素及统计，原始数据gzip无损；V3 真实浏览器双宽度遍历32配置及导出。
复现 node test.cjs; node generate.cjs; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。

有限观察：32组中匹配相对均衡的 TV 更低22组、持平10组；KS 和归一化 W1 各更低26组、更高2组、持平4组。64×64四级并列源匹配偏亮参考的 TV=0.98022（均衡0.98438），但 W1=0.10098（均衡0.08694），KS=0.24780（均衡0.24609）；同灰度不能分裂，匹配并不保证所有距离更小。仅这些有限合成数据及此CDF约定。

V3 图表明确显示同一纵轴概率的四组实际直方图，以及精确离散阶梯 CDF（不对并列跳跃做斜线插值）。
