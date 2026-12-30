# 球面接触弹性谱 P452
离线 HTML；学习无黏附、无摩擦 Hertz 理想球-平面解析接触。接触局域被视为线弹性半空间。
- MIT [Mechanics and Materials II, lab 1 Hertzian contact](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/ada113f8904250a71dee71f0fdd8c20b_lab_1.pdf) 明确线弹性材料的接触本身仍非线性以及压力分布，直接课堂需求。
- NIST [Elastic Compression of Spheres and Cylinders](https://emtoolbox.nist.gov/Publications/NationalStandardsLaboratoryTechnicalPaperNo25.asp) 光滑、无摩擦、弹性范围假设。
- Stanford [Hertz theory pressure and force](https://srb2.sites.stanford.edu/sites/g/files/sbiybj22311/files/media/file/srb2018_ppt1_kerimov.pdf#page=27) 球接触压力、载荷与压入量关系。
- NIST [Indentation analysis](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930876) 等效模量及理想无黏附接触限制。
R 1–100 mm，F 0–1000 N，E1/E2 1–400 GPa，ν 0–0.49。E* 两材料联合模量，a、δ、p0、刚度按 Hertz。压力积分采用 r/a=sin u 变换与128段 Simpson，避免直接端点根号变化；校核力闭合与压入量反算。F=0 用其连续极限 a=δ=p0=k=0；没有有限面积接触，归一化图与相对残差无意义。a/R<=0.05 只是本页局部几何提示，不能说明弹性适用或材料不会屈服；超出时结果仅作数学外推。示意图接触宽度夸大，不代表真实变形形状。非实际设备认证、接触疲劳或失效计算。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
