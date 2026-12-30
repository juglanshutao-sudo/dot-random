# 光纤接收锥图解 P482
打开 index.html，离线直阶跃型光纤子午光线教学。
- UT Knoxville [optical waveguide summary](https://labs.phys.utk.edu/mbreinig/phys421/modules/m12/summary.html) 阶跃芯包层和 n_i sin(接收半角) 数值孔径定义。
- UCF [Integrated Photonics](https://photonics.creol.ucf.edu/wp-content/uploads/sites/4/2019/06/Integrated_Photonics_2016.pdf#page=17) 接收角及孔径。
- OGI [ECE532 fiber collection](https://omlc.bme.ogi.edu/classroom/ece532/class1/collect_fiber.html) 明确外介质n0及侧壁判定。
- OpenStax [Total Internal Reflection](https://openstax.org/books/university-physics-volume-3/pages/1-4-total-internal-reflection) 全反射基础真实课程需求。
n₀,n₁,n₂∈[1,3]，n1>n2，α0–89.9°。NA=√[(n1−n2)(n1+n2)]；接收半角asin(min(1,NA/n0))。当 NA≥n0 覆盖输入半空间的几何极限，但90°掠射不能保证有限耦合功率。端面可能先发生全反射（n0sinα>n1），端面临界（1e−12容差）只给掠射角90°且不代表正常传入芯层，其余由芯内折射角计算侧壁入射角。侧壁判定采用1e−12绝对容差标识临界，不声称严格全反射；非导引射线只绘第一次相遇点，未描绘折入包层，导引射线仅第一次反射段。轴向光线在理想模型永不撞壁。非现实光纤设备设计，不涉及模式/波动、功率传输、弯曲、相位或施工。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
