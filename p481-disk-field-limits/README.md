# 圆盘电场双极限谱 P481
打开 index.html，离线理想均匀薄圆盘轴向静电问题。真实学习需求：有限尺寸电荷分布如何得到无限平面/点电荷两种极限。
- OpenStax [Calculating Electric Fields of Charge Distributions](https://openstax.org/books/university-physics-volume-2/pages/5-5-calculating-electric-fields-of-charge-distributions) 轴向圆盘积分习题和无限平面极限。
- MIT [Disk: Two Important Limits](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/1bdf7c4df398da70aa8079fecedb2eb3_presentati_w01d2.pdf#page=40) 明确两种物理近似。
- Oregon State [The electric field of a uniform disk](https://books.physics.oregonstate.edu/GSF/disk2.html) 独立环积分。
- UT Knoxville [electric field](https://labs.phys.utk.edu/mbreinig/phys222core/modules/m1/Electric%20field.html) 平面近似适用区。
R=0.1–100 cm，z=0.001–1000 cm，正σ=1–1000 nC/m²，真空 ε₀ 固定8.8541878128e−12，观测 +z。归一化后以稳定有理化表达式避免远场1−近1消减；E点=Q/(4πε₀z²)，E平=σ/(2ε₀)。两近似与精确值的相对误差为比例。28组 R×z 网格完整原始数据；独立60位 mpmath 对环积分分段，核验近/远归一化场及两个误差。报告5%以内样本数、两近似误差较小样本数、最远/最近反例。图 q 在1e−5至1e4，对数误差10⁻¹⁰–10¹⁰。只模拟理想固定分布，不涉及真实电路、电压、安全或设备设计。
复现 node build.cjs；node test.cjs；node experiment.cjs；python oracle.py；CHROME_BIN=/path/to/chromium python browser_test.py。
