# 沉降双阻力谱（P436）
直接打开 index.html，在理想静止均匀连续流体中对比 Stokes 和固定 Cd=0.44 Newton 球沉降两个数学模型。
- OpenStax [University Physics 14 Problems](https://openstax.org/books/university-physics-volume-1/pages/14-problems) 直接提出含浮力的 Stokes 球终端速度推导，真实课程需求。
- [NASA Drag of a Sphere](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-of-a-sphere/) 给出阻力等式和球体 Cd 随 Re 明显变化，固定 Cd 不可全域使用。
- [KIT Particle Reynolds drag chart](https://publikationen.bibliothek.kit.edu/230067794/156600958#page=33) 球形粒子接近常数 Newton 区与临界变化。
- [Penn State Stokes settling lesson](https://www.me.psu.edu/cimbala/me405/Lesson_Notes/ME405_Lesson_14D_Stokes_Particle_Settling.pdf) 校核小球沉降和连续介质前提；[University of Oklahoma 概论](https://www.ou.edu/content/dam/pacs/laurance-reid/documents/general/fundamentals_2018_for_website.pdf#page=11) 给出 Cd=0.44 与有限 Re 范围。
只考虑 0.01–10 mm 半径、球密度 500–10000、流体密度 500–2000 kg/m³ 且球更密、黏度 0.0005–10 Pa·s、t 0–10000 s。忽略附加质量、壁面、历史力、相互作用、材料和流体变化。g=9.81，常数Cd=.44。终端 Re 低于等于0.1 与1000–200000 是保守教学判据而非严格保证；即使 Newton 终端判据合适，其 t≈0 时仍不适用，曲线仅演示闭式数学模型。两模型均可失效。图的纵轴各自归一化，不说明速度数值相同。不得将其用于设备选型、安全、真实沉降工艺。
复现：node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
