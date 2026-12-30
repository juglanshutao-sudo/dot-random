# 调色板分组实验
三类16×16合成图（渐变噪声、四色聚簇、条纹）×3种子×K=2/4/8，另纯色3种子K=1，共30等K配置。中值切分取最大颜色跨度盒/通道，按像素重复数排序选最接近中位且不切同色；K-means首色种子、最远点补种、至多30迭代，四舍五入整数RGB中心，空簇保持。两法都最近色重构、同样的整数调色板、同K且独立检验K种不同色，SSE与每通道MSE。仅此合成样本不推广主观视觉质量，不加抖动。K超过原始唯一颜色数拒绝。可证伪假设K-means全部优于或等于中值切分。原始raw.json.gz及解压SHA；node generate_data.cjs重新生成JSON，python verify_raw.py核验60调色板及像素指标、Lloyd误差非增。CSV12小数。
- [Heckbert原始论文](https://publications.ri.cmu.edu/color-image-quantization-for-frame-buffer-display)
- [Bloomberg Leptonica中值切分报告](https://www.leptonica.org/papers/mediancut.pdf#page=1)
- [scikit-learn公开色彩量化使用案例](https://sklearn.org/stable/auto_examples/cluster/plot_color_quantization.html)
V0红；V1固定种子算法及独立原始数据核验；V2三图/调色板/CSV；V3双宽真实30选择及CSV；node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
