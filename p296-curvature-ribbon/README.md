# 曲率丝带
归一化弧长 s∈[0,2]、曲率变化率 α∈[-4,4]，初始方向0。κ=αs、θ=αs²/2，坐标按复合Simpson 1024等分积分。独立复指数Taylor积分级数和实际浏览器mpmath高精积分验证。有限曲线可视，非道路/轨道设计。
- [Raph Levien论文曲率内蕴定义](https://levien.com/phd/frame.pdf#page=41)
- [NIST DLMF Fresnel积分](https://dlmf.nist.gov/7.2)
- [GeoGebra公开互动教学需求](https://www.geogebra.org/m/pPu6Kb3z)
V0红积分测试；V1数值模型与独立级数；V2曲线点、切法向、SVG；V3双宽24高精度实操作/导出。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
