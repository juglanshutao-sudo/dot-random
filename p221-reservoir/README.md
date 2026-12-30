# 流中抽签（P221）
直接打开 index.html。合成递增、周期及阶跃数据，N整除k，样本数完全相同。Algorithm R 逐个更新k位蓄水池；32位确定性混合伪随机整数用拒绝采样避免取模偏差，但不声称伪随机独立。系统抽样固定或随机起点；随机起点均匀的理论无偏性与周期失配的高方差并不矛盾。固定前缀/固定起点可严重偏离。100个种子实际逐次计算，误差对总体精确均值；非普适或硬件性能结论。实验1200组原始序列、样本位置、均值与差值见 evidence/experiment.json.gz（gzip -dc 解压，未压缩 SHA256 见 evidence/experiment.sha256）。node experiment.cjs复现。
参考/真实需求：NIST流式蓄水池算法 https://xlinux.nist.gov/dads/HTML/reservoirSampling.html；美国国家科学院大数据流抽样章节 https://www.nationalacademies.org/read/18374/chapter/10；加拿大统计局系统抽样与周期风险 https://www150.statcan.gc.ca/n1/edu/power-pouvoir/ch13/prob/5214899-eng.htm。
V0 先写样本预算/理论起点与分布检验，缺模型真实红；V1 实现模型、单测与1200组实验；V2 可修改参数、抽中位置与RMSE表；V3 双尺寸实际离线Chromium，输入修改清结果。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
