# 色点观察室 P71
双击 index.html。切换原创梯度/纹理、固定调色板，点击固定实验并下载原始 CSV。
## 实验协议
96×64、编码RGB，固定种子11–22，三图样×四调色板，共144配对（288算法运行）；梯度重复种子不是独立样本。最近邻平方欧氏距离，固定左至右光栅 Floyd–Steinberg，保留未剪裁中间误差，边界不重新分配，调色板完全一致。像素MSE vs 不重叠8×8块通道均值差平方。可证伪假设：扩散使块均值MSE更低且像素MSE不更低。后半由最近邻逐像素最优性保障；前半需实测。数据见 evidence/experiment.json 和 CSV；精确结果 evidence/v2-result.txt，局限：种子重复梯度、固定图样、非感知指标、非统计总体，不评价审美。
## 核实参照及需求
- [ImageMagick -dither/-remap options](https://imagemagick.org/command-line-options/)：真实工程需要固定调色板与误差扩散开关。
- [ImageMagick usage color quantization](https://usage.imagemagick.org/quantize/)：空间分辨率与颜色近似权衡。
- [Magick++ Image API](https://imagemagick.org/magick%2B%2B/Image%2B%2B.html)：Floyd–Steinberg 扩散及色彩空间影响。
## 复现及迭代
V0 core.js 量化及测试 evidence/v0-test.txt；V1 对照三画布界面；V2 固定实验原始记录、误差定义、反例和 CSV；V3 Chromium 实际下载 CSV 逐项比较 Node 结果、空及零种子、双端截图。node --test test.cjs；python build.py；CHROME_BIN=<Chromium executable> python browser_test.py。作者测试，待独审。
