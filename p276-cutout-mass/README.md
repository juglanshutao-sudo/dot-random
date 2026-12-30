# 挖孔薄板质量惯量
均匀薄片，矩形板减圆孔与矩形孔，面密度kg/m²，输入毫米，计算质量、质心与质心/原点极惯量及分项质量惯量（kg·m²，不是面积惯量）。孔洞至少0.01mm距外缘、互相不重叠并保留至少0.01mm间距；4ε×尺寸范围处理机器舍入。圆孔作为负圆盘，矩孔负矩形，移至统一质心与原点的轴，平行轴校验。仅理想刚体课堂模型，不作现实结构或承载判断。
公开需求及核实参照：
- Penn State Mechanics Map mass moments composite parts，孔洞负质量、平行轴及课堂实例：https://mechanicsmap.psu.edu/websites/A2_moment_intergrals/A2-10_mass_moments_composite/massmomentcomposite.html
- Feynman Lectures Ch19 质心、均匀板极惯量及平行/垂直轴定理：https://www.feynmanlectures.caltech.edu/I_19.html
- Illinois Mechanics Reference，组合刚体质量惯量统一轴求和：https://mechref.engr.illinois.edu/dyn/rem.html
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
